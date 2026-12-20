#!/usr/bin/env python3
"""Local Decisions desk: current queue, exact replies, transport and owner receipts."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sqlite3
import threading
import webbrowser

import delivery
import history
import briefs
from notifications import Notifications
from authorization import app_only_enabled
from pilot_files import PilotStore, Repo, RESPONSES, RECEIPTS, strict_json
from queue_store import QueueStore, QUEUE, REPLIES, open_rows, unit_for
from server import make_server
from store import HERE, identifier, reader

ACCEPTANCE = "PROME/decisions/app-acceptance.json"
BUILD_FILES = ("author_card.py", "app.py", "desk.html", "queue_store.py", "delivery.py", "pilot_files.py", "store.py", "server.py", "owner_receipt.py", "options.py", "history.py", "briefs.py", "authorization.py", "notifications.py", "notification_hook.py")
PILOT_SOURCE = "PROME/proposals/2026-10-30_wq558-l884-pilot-source.md"
POWERSHELL = "/mnt/c/Windows/System32/WindowsPowerShell/v1.0/powershell.exe"


def build_hashes():
    values = {name: hashlib.sha256((HERE / name).read_bytes()).hexdigest() for name in BUILD_FILES}
    for name in ("PROME/tools/willq_view.py", "AGENTS/CATO/prototypes/decisions/comparison/render.py",
                 "scripts/safe-push.sh", "scripts/install-git-hooks.sh", "scripts/claim_check.py", "scripts/orphan_check.sh",
                 "AGENTS/CATO/decisions/.gitignore",
                 "AGENTS/CATO/prototypes/decisions/mvp/.gitignore",
                 "scripts/githooks/commit-msg", "scripts/githooks/pre-commit", "scripts/githooks/pre-push", "scripts/account_guard.py"):
        values[name] = hashlib.sha256((reader.ROOT / name).read_bytes()).hexdigest()
    return values


def accepted(repo):
    try:
        if repo.git("config", "--get", "core.hooksPath").strip() != "scripts/githooks":
            raise ValueError("Expected the repository's reviewed Git hooks")
        raw = repo.read(ACCEPTANCE, clean=True, prefix="PROME/decisions")
        if repo.read(ACCEPTANCE, "origin/master") != raw:
            raise ValueError("Acceptance is not published")
        record = strict_json(raw)
        if record.get("schema_version") != "decisions-app-acceptance/1" or record.get("build_hashes") != build_hashes():
            raise ValueError("This installed build is not yet enabled for replies")
        if record.get("queue_responses") is not True or record.get("matching_chat_confirmation") is not True or record.get("confirmation_policy") != "explicit-reversible-internal/1":
            raise ValueError("Daily reply contract is not accepted")
        review = record["independent_review"]
        repo.git("merge-base", "--is-ancestor", review["commit"], "origin/master")
        repo.read(review["path"], review["commit"], prefix="PROME").strip()
        return True, ""
    except (ValueError, KeyError, TypeError, AttributeError, OSError, subprocess.CalledProcessError) as error:
        return False, "Replies are unavailable: " + str(error)



def past_save(repo, wq, card):
    """Display-only, fail open to Follow-through on incomplete evidence."""
    if (card["group"] != "Follow-through" or card["receipt"] or card["conflict"]
            or len(card["events"]) != 1 or card.get("delivery") != "saved"
            or not card["delivery_block"] or card["can_respond"] or card["can_deliver"]):
        return False
    try:
        published = repo.git("rev-parse", "origin/master").strip()
        if any(wq in open_rows(repo.read(QUEUE, ref)) for ref in ("HEAD", published)):
            return False
        lines = repo.read("PROME/registry/WQ_LEDGER.tsv", published).splitlines()
        header = lines[0].split("\t")
        if header[0] != "wq":
            return False
        status = header.index("status_after")
        for line in reversed(lines[1:]):
            if line.startswith(wq + "\t"):
                cells = line.split("\t")
                return len(cells) == len(header) and cells[status] == "RULED"
    except (ValueError, OSError, subprocess.CalledProcessError, IndexError, KeyError):
        pass
    return False


def check_errors(state):
    return list(dict.fromkeys(state["errors"] + state["source_errors"]))


class Desk:
    html_path = HERE / "desk.html"

    def __init__(self, repo, state, enable_responses=False):
        self.repo, self.state, self.requested = repo, Path(state), enable_responses
        self.state.mkdir(parents=True, exist_ok=True)
        self.lock = threading.RLock()
        self.sync_receipt = None
        self.stores = {}
        self.notifications = Notifications(self.state)
        self.loaded_hashes = build_hashes()

    def permissions(self):
        if build_hashes() != self.loaded_hashes:
            return False, "Application files changed. Reopen Decisions before responding."
        ok, reason = accepted(self.repo)
        return self.requested and ok, reason or ("Preview only." if not self.requested else "")

    def queue_store(self, wq, enabled):
        store = self.stores.get(wq)
        if not store:
            store = QueueStore(self.state / ("queue-" + wq + ".sqlite3"), self.repo, wq, enabled)
            self.stores[wq] = store
        store.enabled = enabled
        return store

    def display(self):
        with self.lock:
            enabled, limit = self.permissions()
            cards, errors, source_errors, rows = [], [], [], {}
            app_authority = app_only_enabled(self.repo)
            try:
                rows = open_rows(self.repo.path(QUEUE).read_text())
            except (ValueError, OSError) as error:
                errors.append("Queue unavailable: " + str(error))
            ids = set(rows)
            for path in self.state.glob("queue-*.sqlite3"):
                wq = path.stem.removeprefix("queue-")
                if (re.fullmatch(r"[1-9][0-9]*[a-z]?", wq)
                        and self.queue_store(wq, enabled).responses()["events"]):
                    # Viewing creates a snapshot cache, not a pending answer.
                    # A later owner closure must not turn an empty cache into
                    # a missing-source error that disables the whole desk.
                    ids.add(wq)
            for path in self.repo.files(REPLIES):
                try:
                    event = strict_json(self.repo.read(path, clean=True, prefix=REPLIES))
                    wq = event["display"]["record"]["wq_id"]
                    if not re.fullmatch(r"[1-9][0-9]*[a-z]?", wq):
                        raise ValueError("Invalid saved WQ")
                    ids.add(wq)
                except (KeyError, ValueError, OSError, subprocess.CalledProcessError) as error:
                    errors.append(path + ": " + str(error))
            # An orphan receipt must be visible even when its response disappeared.
            known_paths = set(self.repo.files(REPLIES) + self.repo.files(RESPONSES))
            for path in self.repo.files(RECEIPTS):
                parts = path.split("/")
                eid = parts[-2] if len(parts) == 5 else ""
                if not re.fullmatch(r"[0-9a-f]{32}", eid) or not any(f"{prefix}/{eid}.json" in known_paths for prefix in (REPLIES, RESPONSES)):
                    errors.append("Receipt without a committed response: " + path)
            for wq in sorted(ids, key=lambda x: (rows.get(x, {}).get("due") or "9999", x)):
                try:
                    card = self.queue_store(wq, enabled and not errors).display()
                    if card["last"]:
                        card["delivery"] = delivery.delivery_state(self.repo, card["last"])
                        if card["delivery"].startswith("published without"):
                            card["can_deliver"] = False
                            card["delivery_block"] = "Delivery is incomplete. Save a new response version before sending; earlier words are preserved."
                    for e in card["events"]:
                        card.setdefault("event_delivery", {})[e["id"]] = delivery.delivery_state(self.repo, e)
                    if wq in rows and rows[wq]["kind"] == "DECISION":
                        if card["errors"] and card["group"] != "History":
                            source_errors.extend("WQ-" + wq + ": " + msg for msg in card["errors"])
                        elif not card["unit"]["proposal"]["choices"]:
                            warning = "No options card. Read the full wording before writing a response."
                            card["options_notice"] = warning
                            source_errors.append("WQ-" + wq + ": " + warning)
                    if not errors and wq not in rows and past_save(self.repo, wq, card):
                        card["group"] = "History"
                        card["past_save"] = True
                    cards.append(card)
                except (ValueError, TypeError, KeyError, AttributeError, OSError, subprocess.CalledProcessError) as error:
                    source_errors.append("WQ-" + wq + ": " + str(error))
                    if wq in rows:
                        cards.append({"wq_id": wq, "unit": unit_for(rows[wq]), "hash": None,
                                      "group": "Tasks for me" if rows[wq]["kind"] == "HANDS" else "Decisions",
                                      "last": None, "receipt": None, "can_respond": False,
                                      "errors": [str(error)], "response_type": "queue"})
            # Preserve the completed real pilot in its original event dialect/store.
            if self.repo.files(RESPONSES):
                try:
                    pilot = PilotStore(self.state / "wq558.sqlite3", self.repo, PILOT_SOURCE, "558", "558.L884")
                    data = pilot.display()
                    events = data["responses"]["events"]
                    if events:
                        e = events[-1]
                        receipt = data["responses"]["integrated"].get("558.L884") or data["responses"]["receipts"].get(e["id"])
                        completed = None
                        if receipt and receipt["state"] == "integrated":
                            line = self.repo.read("PROME/DOCKET.tsv").splitlines()[883]
                            columns = line.split("\t")
                            if len(columns) > 3 and columns[3].startswith("RESOLVED") and "WQ-558" in columns[3]:
                                completed = {"label": "PROME reports implementation complete", "evidence": columns[3],
                                             "path": "PROME/DOCKET.tsv", "line": 884}
                        cards.append({"wq_id": "558", "unit": data["snapshot"]["record"]["units"][0],
                                      "snapshot": data["snapshot"], "hash": data["hash"], "last": e, "events": events,
                                      "receipt": receipt, "group": "History" if receipt and receipt["state"] == "integrated" else "Follow-through",
                                      "errors": [x["reason"] for x in data["import_errors"]], "can_respond": False,
                                      "delivery": delivery.delivery_state(self.repo, e), "response_type": "pilot",
                                      "completion": completed})
                except (ValueError, OSError, subprocess.CalledProcessError, IndexError) as error:
                    errors.append("Pilot history unavailable: " + str(error))
            if errors:
                for card in cards:
                    card["can_respond"] = False
            for card in cards:
                card["requires_confirmation"] = (card.get("requires_confirmation", True) or not app_authority
                                                 or bool(card.get("last") and not app_only_enabled(self.repo, card["last"])))
                historical = card["group"] == "History" or bool(card.get("errors"))
                card.update(briefs.presentation(card.get("snapshot") or {}, historical=historical))
                try:
                    if card.get("last") and card.get("receipt"):
                        self.notifications.acknowledge(card["last"]["id"])
                    elif card.get("last") and card.get("delivery") == "delivered":
                        self.notifications.enqueue(self.repo, card["last"])
                except (ValueError, OSError, subprocess.SubprocessError, sqlite3.Error):
                    pass  # Publication and owner receipts remain authoritative.

                card["saved_briefs"] = {event["id"]: briefs.presentation(event["display"], historical=True)
                                        for event in card.get("events", [])}
            try:
                notification = self.notifications.status()
            except (OSError, sqlite3.Error):
                notification = {"state": "unknown", "message": "PROME notification is unavailable. Published answers remain delivered."}
            rulings = history.recent(self.repo)
            remote = self.repo.git("remote", "get-url", "origin").strip().removesuffix(".git")
            match = re.fullmatch(r"(?:https://github\.com/|git@github\.com:)([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)", remote)
            return {"mode": "decisions-desk", "cards": cards, "errors": errors, "source_errors": source_errors, "limit": limit,
                    "source_url": "https://github.com/" + match[1] + "/blob/" if match else None,
                    "rulings": rulings, "notification": notification,
                    "can_deliver": enabled and not errors, "sync": self.sync_receipt,
                    "head": self.repo.git("rev-parse", "HEAD").strip()}

    def save(self, request):
        with self.lock:
            state = self.display()
            unit = request.get("unit_id") if isinstance(request, dict) else None
            card = next((c for c in state["cards"] if c["unit"]["id"] == unit), None)
            if not card or card["response_type"] != "queue":
                raise ValueError("Select a current queue item")
            store = self.stores[card["wq_id"]]
            if not card["can_respond"]:
                store.enabled = False
            return store.save(request)

    def operate(self, path, request):
        with self.lock:
            if path == "/api/sync":
                self.sync_receipt = delivery.sync(self.repo)
                return self.sync_receipt
            if path == "/api/deliver":
                eid = identifier(request.get("id"))
                state = self.display()
                if not state["can_deliver"]:
                    raise ValueError("Delivery is unavailable until final acceptance or reconciliation")
                card = next((c for c in state["cards"] if c.get("last") and c["last"]["id"] == eid), None)
                if card is None:
                    raise ValueError("Only the latest saved response can be delivered; review its replacement")
                if not card.get("can_deliver"):
                    raise ValueError(card.get("delivery_block") or "This item needs reconciliation before delivery")
                event = card["last"]
                def guard():
                    if not self.permissions()[0]:
                        raise ValueError("Acceptance or application changed during delivery; reopen Decisions")
                store = self.stores[card["wq_id"]]
                result = delivery.deliver(self.repo, event, guard=guard,
                                          local_events=lambda: store.responses()["events"])
                try:
                    result["notification"] = self.notifications.enqueue(self.repo,event)
                    result["message"] += " Delivered; PROME has not yet acknowledged reading it. " + result["notification"]["message"]
                except (ValueError,OSError,subprocess.SubprocessError,sqlite3.Error):
                    result["message"] += " Delivery succeeded; notification is unconfirmed."
                return result
            raise ValueError("Unknown desk operation")


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--open-browser", action="store_true")
    p.add_argument("--preview", action="store_true")
    p.add_argument("--check", action="store_true")
    p.add_argument("--pause", action="store_true")
    p.add_argument("--state", type=Path, default=HERE / "local-state")
    p.add_argument("--port", type=int, default=0)
    args = p.parse_args(argv)
    try:
        desk = Desk(Repo(reader.ROOT), args.state, enable_responses=not args.preview)
        initial = desk.display()
        if args.check:
            errors = check_errors(initial)
            print(json.dumps({"cards": len(initial["cards"]), "errors": errors,
                              "acceptance": initial["limit"], "host": __import__('socket').gethostname()}, indent=2))
            return 1 if errors else 0
        server = make_server(desk, args.port)
        url = f"http://127.0.0.1:{server.server_port}/"
        print("Decisions: " + url, flush=True)
        print("Keep this window open. Ctrl+C closes the service.", flush=True)
        if args.open_browser:
            if Path(POWERSHELL).exists():
                subprocess.run([POWERSHELL, "-NoProfile", "-Command", f"Start-Process '{url}'"], check=True, timeout=15)
            else:
                webbrowser.open(url)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
        finally:
            server.server_close()
        return 0
    finally:
        if args.pause:
            input("Press Enter to close this window.")


if __name__ == "__main__":
    raise SystemExit(main())
