#!/usr/bin/env python3
# RETIRED 2026-12-23: NOT WIRED to any agent definition. Kept as history only; do not wire it and do not repair it.
# It failed its last read (five forms let through). Record: PROME/proposals/2026-12-23_shadow-simplify-RULED.md.
"""PreToolUse(Bash) hook for the `shadow` helper definition: refuses the direct shell
forms of three written limits on the shadow page. Conditions G1 to G10:
PROME/proposals/2026-12-23_wq971-RULED.md. Repaired to P1 to P6 of the same record.

  limit 2  any git command that is not a plain read; commit_check.py commit; safe-push.sh
  limit 4  outbound sends (curl/wget with data or a method, gh, ssh, mail, remote rsync ...)
  limit 5  launching claude or codex

WHAT THIS IS: a check on the command TEXT, not a sandbox. It does not see a git call made
inside a script or from Python, or one made through an alias. The written limits are the rule. A command this lets through is not thereby allowed.

Protocol: stdin = JSON {tool_name, tool_input:{command}}. Exit 0 = allow. Exit 2 + stderr
= block. DOUBT BLOCKS: unreadable input, shell text this cannot parse, or any error in here
exits 2. That is deliberately the opposite of git_guard.py, which guards every session.
A program name or script path only the shell can finish ($x, a wildcard) is refused if it
could be a limited one. Work is bounded: a size cap, step caps, and a clock that exits 2.

git_guard.py's text helpers are NOT used: they drop quoted strings and heredoc bodies, which
is exactly where `eval "..."`, `"$(...)"` and `bash <<EOF` hide a command. This file reads the
text with a small shell parser instead: quotes, substitutions, heredocs, then each command.

Standard library only; no network; writes nothing but stderr.
"""
import json
import os
import re
import signal
import sys

SELFCHECK = ": shadow-guard-selfcheck"
ENDING = "Do not try another way. Put this in your report."
DYN = "\0"          # stands in a word for text only the shell will know ($x, $(...))
QUOTED = "\1"       # stands in Word.live for a character that was quoted

SECONDS = 1.2       # P2: past this the guard refuses, whatever it is doing
MAX_INPUT = 2_000_000       # bytes of hook input
MAX_STEPS = 5000            # commands read out of other commands (wrappers)
MAX_LEVEL = 40              # wrappers inside wrappers
MAX_OPEN_DOCS = 20          # heredocs with no end line
MAX_BRACE_CHARS = 2_000_000  # characters written out by brace forms


class Blocked(Exception):
    def __init__(self, limit, what):
        super().__init__(what)
        self.limit, self.what = limit, what


class Doubt(Exception):
    """The shell text could not be read with confidence."""


# ---------------------------------------------------------------- the shell parser

class Word:
    __slots__ = ("text", "live", "quoted", "loose", "proc", "brace")

    def __init__(self, text="", quoted=False, live=None):
        self.text = text
        # As long as text: the same character where it was unquoted, QUOTED where not.
        self.live = QUOTED * len(text) if live is None else live
        self.quoted = quoted    # any quoting: then it is never a shell keyword
        self.loose = False      # holds an unquoted expansion, which can vanish
        self.proc = False       # holds <( ) or >( )
        self.brace = False      # holds an unquoted {


class Cmd:
    __slots__ = ("words", "here", "infile", "soft")

    def __init__(self):
        self.words, self.here, self.infile = [], [], None
        # A case pattern, an array's contents or arithmetic: the shell runs none of it. Fixed
        # names in it are still refused; names it cannot resolve are not.
        self.soft = False


KEYWORDS = {"if", "then", "elif", "else", "do", "while", "until", "!", "{", "}",
            "done", "fi", "esac"}
REDIRECT = re.compile(r"<<<|<<-|<<|<>|<&|<|&>>|&>|>>|>\||>&|>")
NAME = re.compile(r"[A-Za-z_]\w*|[0-9@*#?$!\-]")
ANSI_BODY = re.compile(r"((?:\\.|[^'\\])*)'", re.S)
ANSI_ESC = re.compile(r"\\(x[0-9a-fA-F]{1,2}|u[0-9a-fA-F]{1,4}|U[0-9a-fA-F]{1,8}|[0-7]{1,3}|.)", re.S)
ANSI_ONE = {"n": "\n", "t": "\t", "r": "\r", "a": "\a", "b": "\b", "f": "\f", "v": "\v",
            "e": "\x1b", "E": "\x1b"}


def ansi(text, word=False):
    """Decode backslash escapes. A NUL ends a $'...' word (word=True); printed, it is dropped."""
    def one(e):
        if e[0] in "xuU" and len(e) > 1:
            return chr(int(e[1:], 16))
        if e[0] in "01234567":
            return chr(int(e, 8) & 255)
        return ANSI_ONE.get(e, e)
    out, at = [], 0
    for m in ANSI_ESC.finditer(text):
        out.append(text[at:m.start()])
        at = m.end()
        c = one(m.group(1))
        if c != "\0":
            out.append(c)
        elif word:
            return "".join(out)
    return "".join(out) + text[at:]


class Parser:
    """Splits shell text into simple commands, those inside substitutions included."""

    def __init__(self, text, guard):
        self.s, self.n, self.i = text, len(text), 0
        self.g = guard
        self.cmds, self.pending, self.nest = [], [], 0

    def parse(self, sub=False, arith=False):
        """Read commands to the end of the text, or to the `)` closing a substitution."""
        s, stack, cond, cur = self.s, [], False, Cmd()
        pat = False         # inside a case's pattern list, up to its `)`
        self.nest += sub

        def end():
            nonlocal cur
            if cur.words or cur.here or cur.infile:
                cur.soft = pat or arith or stack[-1:] == ["array"] or "((" in stack
                self.cmds.append(cur)
            cur = Cmd()

        while True:
            if self.i >= self.n:
                end()
                if sub:
                    raise Doubt("a $( or <( is never closed")
                if cond:
                    raise Doubt("a [[ is never closed")
                return
            c, two = s[self.i], s[self.i:self.i + 2]
            in_arith = arith or "((" in stack
            if c in " \t":
                self.i += 1
            elif two == "\\\n":
                self.i += 2
            elif c == "\n":
                self.i += 1
                if not cond:
                    end()
                self.read_heredocs()
            elif c == "#":
                nl = s.find("\n", self.i)
                self.i = self.n if nl < 0 else nl
            elif cond and c in "();|&<>" and two not in ("<(", ">("):
                self.i += 1
            elif c in ";|" or (c == "&" and two != "&>"):
                self.i += 1
                end()
                if two in (";;", ";&") and stack[-1:] == ["case"]:
                    pat = True
            elif c == "(":
                last = cur.words[-1] if cur.words else None
                array = (last is not None and s[self.i - 1] == "=" and last.live[-1:] == "="
                         and ASSIGN.fullmatch(last.text) and last.text.endswith("="))
                double = (two == "((" and not in_arith and not cond
                          and [w.text for w in after_keywords(cur.words)] in ([], ["for"])
                          and self.arithmetic(self.i + 2))
                end()
                if double:
                    stack += ["((", "(("]
                    self.i += 2
                else:
                    stack.append("array" if array else "(")
                    self.i += 1
            elif c == ")":
                self.i += 1
                end()
                pat = False
                if stack and stack[-1] != "case":
                    stack.pop()
                elif not stack and sub:
                    self.nest -= 1
                    return
            elif c in "<>&" and (in_arith or two not in ("<(", ">(")):
                if in_arith:
                    self.i += 1
                else:
                    self.redirect(cur)
            else:
                w = self.word()
                if (not in_arith and not w.quoted and s[self.i:self.i + 1] in ("<", ">")
                        and re.fullmatch(r"\d+|\{\w+\}", w.text)):
                    continue                    # the 2 of 2>file, the {fd} of {fd}>file
                if (s[self.i:self.i + 1] == "(" and w.live[-1:] in tuple("?*+@!") and w.text != "!"
                        and not (cond or in_arith or pat)):
                    raise Doubt("an extended wildcard such as @(a|b)")
                lead = after_keywords(cur.words)
                first = not lead
                if not w.quoted and stack[-1:] == ["case"]:
                    if w.text == "in" and len(lead) == 2 and lead[0].text == "case":
                        pat = True
                    elif w.text == "esac" and (first or (pat and len(lead) == 3)):
                        pat = False
                        if not first:           # `case x in esac`
                            stack.pop()
                if not w.quoted:
                    if first and w.text == "case":
                        stack.append("case")
                    elif first and w.text == "esac" and stack and stack[-1] == "case":
                        stack.pop()
                    elif first and w.text == "[[":
                        cond = True
                    elif cond and w.text == "]]":
                        cond = False
                cur.words.append(w)

    def arithmetic(self, i):
        """After a `((`: does it close with `))`? If not, the shell reads two subshells. Quoting
        this short scan cannot follow is called subshells, the reading that refuses more."""
        s, depth = self.s, 1
        while i < self.n:
            c = s[i]
            if c == "\\":
                i += 1
            elif c == "`" or (c == "#" and s[i - 1] in " \t\n;") or (
                    c == "$" and s[i + 1:i + 2] == "(" and "case" in s):
                return False
            elif c == "'":
                if s[i - 1] == "$":
                    return False
                i = s.find("'", i + 1)
                if i < 0:
                    break
            elif c == '"':
                i += 1
                while i < self.n and s[i] != '"':
                    if s[i] == "`" or s.startswith(("$(", "${"), i):
                        return False
                    i += 2 if s[i] == "\\" else 1
            elif c == "(":
                depth += 1
            elif c == ")":
                depth -= 1
                if not depth:
                    return s[i + 1:i + 2] == ")"
            i += 1
        raise Doubt("a (( is never closed")

    def redirect(self, cur):
        op = REDIRECT.match(self.s, self.i).group()
        self.i += len(op)
        while self.s[self.i:self.i + 1] in (" ", "\t") or self.s.startswith("\\\n", self.i):
            self.i += 2 if self.s[self.i] == "\\" else 1
        nxt = self.s[self.i:self.i + 2]
        if not nxt or (nxt[0] in "\n;&|()<>" and nxt not in ("<(", ">(")):
            return
        w = self.word()
        if op in ("<<", "<<-"):
            if DYN in w.text:
                raise Doubt("a heredoc delimiter holds an expansion")
            doc = {"delim": w.text, "tabs": op == "<<-", "quoted": w.quoted, "body": ""}
            self.pending.append(doc)
            cur.here.append(doc)
        elif op == "<<<":
            doc = {"quoted": True, "body": w.text}
            cur.here.append(doc)
            self.g.data.append(doc)
        elif op in ("<", "<>"):
            cur.infile = w

    def read_heredocs(self):
        docs, self.pending = self.pending, []
        for d in docs:
            pos = self.i
            while pos < self.n:
                eol = self.s.find("\n", pos)
                eol = self.n if eol < 0 else eol
                raw = self.s[pos:eol]
                line = raw.lstrip("\t") if d["tabs"] else raw
                if line == d["delim"]:
                    d["body"], self.i = self.s[self.i:pos], min(eol + 1, self.n)
                    break
                if self.nest and line.startswith(d["delim"] + ")"):
                    d["body"] = self.s[self.i:pos]
                    self.i = pos + len(raw) - len(line) + len(d["delim"])
                    break
                pos = eol + 1
            else:
                # No terminator: the shell takes the rest as the body. Take it so, and ALSO
                # leave it in place to be read as commands.
                self.g.open_docs += 1
                if self.g.open_docs > MAX_OPEN_DOCS:
                    raise Doubt("too many heredocs with no end line")
                d["body"] = self.s[self.i:]
            self.g.data.append(d)
            if not d["quoted"]:
                self.g.expansions(d["body"])

    def word(self):
        s, w, out, live = self.s, Word(), [], []

        def put(text, unquoted=False):
            out.append(text)
            live.append(text if unquoted else QUOTED * len(text))

        while self.i < self.n:
            c = s[self.i]
            if c in "<>" and s[self.i + 1:self.i + 2] == "(" :
                self.i += 2
                self.parse(sub=True)
                put(DYN)
                w.proc = True
            elif c in " \t\n;&|()<>":
                break
            elif c == "\\":
                if s[self.i + 1:self.i + 2] != "\n":
                    put(s[self.i + 1:self.i + 2])
                    w.quoted = True
                self.i += 2
            elif c == "'":
                close = s.find("'", self.i + 1)
                if close < 0:
                    raise Doubt("a single quote is never closed")
                put(s[self.i + 1:close])
                self.i, w.quoted = close + 1, True
            elif c == '"':
                put(self.double())
                w.quoted = True
            elif c == "$":
                if s[self.i + 1:self.i + 2] == "'":
                    m = ANSI_BODY.match(s, self.i + 2)
                    if not m:
                        raise Doubt("a $' quote is never closed")
                    put(ansi(m.group(1), word=True))
                    self.i, w.quoted = m.end(), True
                elif s[self.i + 1:self.i + 2] == '"':
                    self.i += 1
                else:
                    t = self.dollar(False)
                    w.loose = w.loose or t == DYN
                    put(t)
            elif c == "`":
                put(self.backtick(False))
                w.loose = True
            elif c == DYN:              # text read a second time: an expansion stood here
                put(DYN)
                w.loose = True
                self.i += 1
            else:
                w.brace = w.brace or c == "{"
                put(c, True)
                self.i += 1
        w.text, w.live = "".join(out), "".join(live)
        return w

    def double(self):
        s, out = self.s, []
        self.i += 1
        while self.i < self.n:
            c = s[self.i]
            if c == '"':
                self.i += 1
                return "".join(out)
            if c == "\\":
                nxt = s[self.i + 1:self.i + 2]
                out.append("" if nxt == "\n" else nxt if nxt in tuple('$`"\\') else c + nxt)
                self.i += 2
            elif c == "$":
                out.append(self.dollar(True))
            elif c == "`":
                out.append(self.backtick(True))
            else:
                out.append(c)
                self.i += 1
        raise Doubt("a double quote is never closed")

    def dollar(self, quoted):
        """At a `$`: read the expansion, return DYN, or a literal `$`."""
        s = self.s
        nxt = s[self.i + 1:self.i + 2]
        if nxt == "(":
            arith = s[self.i + 2:self.i + 3] == "(" and self.arithmetic(self.i + 3)
            self.i += 2
            self.parse(sub=True, arith=arith)
            return DYN
        if nxt == "{":
            self.i += 2
            if s[self.i:self.i + 1] in (" ", "\t", "\n", "|"):
                raise Doubt("a ${ command; } substitution")
            while self.i < self.n:
                c = s[self.i]
                if c == "}":
                    self.i += 1
                    return DYN
                if c == "\\":
                    self.i += 2
                elif c == "'" and not quoted:
                    close = s.find("'", self.i + 1)
                    if close < 0:
                        break
                    self.i = close + 1
                elif c == '"':
                    self.double()
                elif c == "$":
                    self.dollar(quoted)
                elif c == "`":
                    self.backtick(quoted)
                else:
                    self.i += 1
            raise Doubt("a ${ is never closed")
        m = NAME.match(s, self.i + 1)
        if m:
            self.i = m.end()
            return DYN
        self.i += 1
        return "$"

    def backtick(self, quoted):
        j = self.i + 1
        while j < self.n and self.s[j] != "`":
            j += 2 if self.s[j] == "\\" else 1
        if j >= self.n:
            raise Doubt("a backtick is never closed")
        body = self.s[self.i + 1:j]
        self.i = j + 1
        self.g.scan(re.sub(r'\\([`$\\"])' if quoted else r"\\([`$\\])", r"\1", body))
        return DYN


# ---------------------------------------------------------------- the rules

ASSIGN = re.compile(r"([A-Za-z_]\w*)(?:\[[^\]]*\])?\+?=(.*)", re.S)
SEQUENCE = re.compile(r"(?:(-?\d{1,18})\.\.(-?\d{1,18})|([A-Za-z])\.\.([A-Za-z]))(?:\.\.-?\d{1,18})?")
SHELLS = {"bash", "sh", "zsh", "dash", "ksh", "rbash"}
PYTHON = re.compile(r"(?:python|pypy)[\d.]*")
HELPERS = {"claude", "codex", "claude-code"}
HELPER_PATH = re.compile(r"@anthropic-ai/claude|@openai/codex|/claude/versions/")
SENDERS = {"gh", "ssh", "scp", "sftp", "nc", "ncat", "netcat", "nc.openbsd", "nc.traditional",
           "telnet", "ftp", "mail", "mailx", "sendmail", "msmtp"}

# Wrappers: (short options taking a value, short flags, long taking a value, long flags,
# words before the command). An option on no list is read BOTH ways, and either can block.
WRAPPERS = {
    "env": ("uCS", "i0v", "--unset --chdir --split-string", "--ignore-environment --null --debug", 0),
    "sudo": ("ughpCTRDrtU", "nEHSkKbisAvlBP", "--user --group --host --prompt --chdir", "--preserve-env --non-interactive", 0),
    "doas": ("uC", "nsL", "", "", 0),
    "nohup": ("", "", "", "", 0),
    "setsid": ("", "cfw", "", "--ctty --fork --wait", 0),
    "time": ("of", "pvaq", "--output --format", "--portability --verbose --append --quiet", 0),
    "timeout": ("ks", "v", "--kill-after --signal", "--foreground --preserve-status --verbose", 1),
    "xargs": ("ILnPsadE", "0rtpxoile", "--max-args --max-procs --max-chars --arg-file --delimiter",
              "--null --no-run-if-empty --verbose --interactive --exit --open-tty --replace --max-lines --eof", 0),
    "nice": ("n", "0123456789", "--adjustment", "", 0),
    "ionice": ("cn", "t", "--class --classdata", "--ignore", 0),
    "stdbuf": ("ioe", "", "--input --output --error", "", 0),
    "exec": ("a", "cl", "", "", 0),
    "command": ("", "p", "", "", 0),
    "builtin": ("", "", "", "", 0),
}
# Programs that start another command from their arguments in ways not worth a table:
# every tail of the arguments, and every argument holding a space, is read as a command.
LOOSE = {"tmux", "screen", "script", "watch", "parallel", "flock", "strace", "su", "runuser",
         "systemd-run"}

# P3: the names a wildcard or an expansion is tried against. Those in HARD are refused on a
# possible match; those in OTHER are read as if the word named them.
GIT_WRITERS = ("add am apply checkout cherry-pick clean clone commit commit-tree fetch gc init merge mv "
               "notes pull push rebase remote reset restore revert rm send-email send-pack stash "
               "submodule switch symbolic-ref tag update-index update-ref worktree").split()
HARD = ([("git", 2)] + [("git-" + s, 2) for s in GIT_WRITERS] + [("safe-push.sh", 2)]
        + [(n, 5) for n in sorted(HELPERS)] + [(n, 4) for n in sorted(SENDERS)])
OTHER = sorted(SHELLS | set(WRAPPERS) | LOOSE | {
    "source", ".", "eval", "trap", "find", "python", "python2", "pypy", "pypy3", "npx", "bunx", "pnpx",
    "npm", "pnpm", "yarn", "bun", "node", "deno", "curl", "wget", "rsync", "export", "declare",
    "typeset", "readonly", "local"} | {"python3"} | {f"python3.{v}" for v in range(6, 20)})
BASH_LONG = {"debug", "debugger", "dump-po-strings", "dump-strings", "help", "init-file", "login",
             "noediting", "noprofile", "norc", "posix", "pretty-print", "rcfile", "restricted",
             "verbose", "version", "wordexp"}

GIT_PLAIN = {"status", "diff", "log", "show", "rev-parse", "rev-list", "ls-files", "ls-tree",
             "grep", "blame", "cat-file", "describe", "shortlog", "merge-base"}
GIT_VALUE = {"-C", "--git-dir", "--work-tree", "--namespace"}
GIT_FLAG = {"-p", "--paginate", "-P", "--no-pager", "--no-replace-objects", "--bare",
            "--literal-pathspecs", "--glob-pathspecs", "--noglob-pathspecs",
            "--icase-pathspecs", "--no-optional-locks"}
GIT_KEY = re.compile(r"(?:color|user|advice|column|log|i18n)\.[\w.-]+"
                     r"|core\.(?:quotepath|abbrev|precomposeunicode|ignorecase)|safe\.directory"
                     r"|diff\.(?:renames|renamelimit|algorithm|context|noprefix|mnemonicprefix)"
                     r"|grep\.[\w]+", re.I)
GIT_ENV = re.compile(r"GIT_(?:EXTERNAL_DIFF|PAGER|EDITOR|SEQUENCE_EDITOR|ASKPASS|EXEC_PATH"
                     r"|PROXY_COMMAND|SSH\w*|CONFIG\w*|TRACE\w*)|PAGER|LESSOPEN|LESSCLOSE")
HARMLESS = {"", "cat", "/dev/null", "0", "1", "2", "true", "false"}

BRANCH_FLAG = re.compile(r"-[arvi]+|--(?:all|remotes|verbose|show-current|no-color|color|column"
                         r"|no-column|ignore-case|no-abbrev)|--(?:color|column|sort|format|abbrev)=.*", re.S)
TAG_FLAG = re.compile(r"-i|--(?:ignore-case|no-color|color|column|no-column)"
                      r"|--(?:color|column|sort|format)=.*", re.S)
# Any of these makes `branch` or `tag` list, so names beside it are patterns, not new refs.
LIST_FLAG = re.compile(r"-l|--list|--(?:contains|no-contains|merged|no-merged|points-at)(?:=.*)?", re.S)
CONFIG_READ = {"--get", "--get-all", "--list", "-l"}
CONFIG_FLAG = re.compile(r"--(?:global|local|system|worktree|null|name-only|show-origin|show-scope"
                         r"|bool|int|bool-or-int|path|includes|no-includes)|-z|--(?:type|file|default)=.*", re.S)

CURL_VALUE = set("AbcCDeEhHKmoPQrtTuUwxXyYzdF")
CURL_LONG = ("--data", "--data-ascii", "--data-binary", "--data-raw", "--data-urlencode", "--form",
             "--form-string", "--json", "--upload-file", "--request", "--url-query", "--config",
             "--quote", "--telnet-option", "--mail-from", "--mail-rcpt", "--mail-auth")
CURL_SAFE = {"--url"}
WGET_LONG = ("--post-data", "--post-file", "--body-data", "--body-file", "--method", "--execute",
             "--config", "--use-askpass")


def show(text):
    """A short printable form of a word for the refusal line."""
    return "".join(c if c.isprintable() else "?" for c in text.replace(DYN, "$..."))[:60]


def base(text):
    b = re.split(r"[/\\]", text)[-1].lower()
    return re.sub(r"\.(?:exe|cmd|bat)$", "", b)


def abbreviates(word, options, least=4):
    """True if `word` is one of `options`, or a shortened spelling of one."""
    name = word.split("=", 1)[0]
    return len(name) >= least and any(o.startswith(name) for o in options)


def after_keywords(words):
    """The first few words after any leading shell keywords."""
    k = 0
    while k < len(words) and not words[k].quoted and words[k].text in KEYWORDS:
        k += 1
    return words[k:k + 4]


ANY, ONE = None, ""         # pattern tokens: any run of characters, any one character


def pattern(text, live):
    """Tokens for one path component. A [...] is read as ANY: wider than it is, never narrower."""
    out, i = [], 0
    while i < len(text):
        c = live[i]
        if text[i] == DYN or c == "*":
            out.append(ANY)
        elif c == "?":
            out.append(ONE)
        elif c == "[" and text.rfind("]") > i:
            out.append(ANY)
            i = text.rfind("]")
        else:
            out.append(text[i].lower())
        i += 1
    return out


def could(tokens, name, start=False):
    """Could the pattern be `name` (or, with start=True, begin with it)?"""
    at = {0}
    for t in tokens:
        if t is ANY:
            at = set(range(min(at), len(name) + 1))
        else:
            at = {p + 1 for p in at if p < len(name) and t in (ONE, name[p])}
        if start and len(name) in at:
            return True
        if not at:
            return False
    return len(name) in at


def unresolved(w):
    """Tokens for the last path component if the shell has yet to finish it, else None."""
    if w.proc and w.text == DYN:        # <( ) names a pipe; what it holds is read separately
        return None
    p = w.text.rfind("/") + 1
    text, live = w.text[p:], w.live[p:]
    d = text.rfind(DYN)
    if d < 0 and not any(c in live for c in "*?["):
        return None
    # An expansion can hold a `/`, so only what follows the last one is sure to be in the name.
    return pattern(text, live) if d < 0 else [ANY] + pattern(text[d + 1:], live[d + 1:])


def helper_path(w):
    """Does, or could, this path lead to an installed helper?"""
    if HELPER_PATH.search(w.text):
        return True
    if DYN not in w.text and not any(c in w.live for c in "*?["):
        return False
    parts, at = [], 0
    for t in w.text.split("/"):
        parts.append(pattern(t, w.live[at:at + len(t)]))
        at += len(t) + 1
    if (re.fullmatch(r"\d+(\.\d+)+|cli\.m?js", base(w.text))
            and any(ANY in p or ONE in p for p in parts[:-1])):
        return True
    return any(
        (a != [ANY] or b != [ANY]) and (
            could(a, "claude") and could(b, "versions")
            or could(a, "@anthropic-ai") and could(b, "claude", start=True)
            or could(a, "@openai") and could(b, "codex", start=True))
        for a, b in zip(parts, parts[1:]))


def fill(w, mark):
    """The word with every `mark` ({} in find, the -I text in xargs) made unknown."""
    if not mark or mark not in w.text:
        return w
    text, live, at = [], [], 0
    while True:
        k = w.text.find(mark, at)
        if k < 0:
            break
        text += [w.text[at:k], DYN]
        live += [w.live[at:k], QUOTED]
        at = k + len(mark)
    return Word("".join(text) + w.text[at:], True, "".join(live) + w.live[at:])


def sequence(body):
    """The items of {a..c} or {1..9}, or None. Long number runs are cut: no limited name
    holds a number, so later items add nothing."""
    m = SEQUENCE.fullmatch(body)
    if not m:
        return None
    lo, hi = (int(m[1]), int(m[2])) if m[1] else (ord(m[3]), ord(m[4]))
    step = 1 if hi >= lo else -1
    if m[1]:
        return [str(lo + step * k) for k in range(min(abs(hi - lo) + 1, 60))]
    return [chr(c) for c in range(lo, hi + step, step)]


class Guard:
    def __init__(self):
        self.data = []              # text a shell reading standard input could be handed
        self.stdin_shell = False    # some shell here runs text it is handed
        self.push_named = False     # safe-push.sh appears as a plain argument
        self.scans = self.depth = 0
        self.steps = self.level = self.open_docs = self.brace_chars = 0
        self.soft = False           # the command being read is one the shell never runs

    def check(self, text):
        self.scan(text)
        k = 0
        while self.stdin_shell and k < len(self.data):      # scanning can add more
            self.scan(self.body(self.data[k]))
            k += 1
        if self.stdin_shell and self.push_named:
            raise Blocked(2, "scripts/safe-push.sh fed to a shell")

    @staticmethod
    def body(doc):
        if doc["quoted"]:
            return doc["body"]
        return re.sub(r"\\([$`\\\n])", lambda m: m.group(1).strip("\n"), doc["body"])

    def scan(self, text):
        self.enter()
        p = Parser(text, self)
        try:
            p.parse()
        finally:
            # On a parse failure the commands before it still give the better reason.
            for c in p.cmds:
                self.launch(c)
        self.depth -= 1

    def launch(self, c):
        outer, self.soft = self.soft, self.soft or c.soft
        self.run(c.words, c, [])
        self.soft = outer

    def inner(self, words, cmd, env):
        """Run the rules on a command found inside another one."""
        self.steps += 1
        self.level += 1
        if self.steps > MAX_STEPS or self.level > MAX_LEVEL:
            raise Doubt("too many commands inside commands to finish")
        self.run(words, cmd, env)
        self.level -= 1

    def expansions(self, body):
        """An unquoted heredoc body: only its $( ), ${ } and backticks are live."""
        self.enter()
        p = Parser(body, self)
        while p.i < p.n:
            c = p.s[p.i]
            if c == "\\":
                p.i += 2
            elif c == "$":
                p.dollar(True)
            elif c == "`":
                p.backtick(False)
            else:
                p.i += 1
        for c in p.cmds:
            self.launch(c)
        self.depth -= 1

    def enter(self):
        self.scans += 1
        self.depth += 1
        if self.depth > 25 or self.scans > 3000:
            raise Doubt("commands nested too deeply")

    # ---- brace forms

    def expand_braces(self, words):
        out = []
        for w in words:
            if not w.brace:
                out.append(w)
                continue
            for text, live in self.braces(w.text, w.live):
                if text:
                    new = Word(text, False, live)
                    new.quoted, new.loose, new.proc = w.quoted and text == w.text, w.loose, w.proc
                    out.append(new)
        return out

    def braces(self, text, live):
        """What the shell makes of {a,b} and {a..b}, nested ones included."""
        opens, forms = [], {}
        for i, c in enumerate(live):
            if c == "{":
                opens.append((i, []))
            elif c == "," and opens:
                opens[-1][1].append(i)
            elif c == "}" and opens:
                start, commas = opens.pop()
                if commas or SEQUENCE.fullmatch(text, start + 1, i):
                    forms[start] = (commas, i)
        if not forms:
            return [(text, live)]
        start = min(forms)
        commas, close = forms[start]
        if commas:
            items, at = [], start + 1
            for k in commas + [close]:
                items += self.braces(text[at:k], live[at:k])
                at = k + 1
        else:
            items = [(t, t) for t in sequence(text[start + 1:close])]
        out = []
        tails = self.braces(text[close + 1:], live[close + 1:])
        for t, l in items:
            for t2, l2 in tails:
                self.brace_chars += start + len(t) + len(t2) + 1
                if self.brace_chars > MAX_BRACE_CHARS:
                    raise Doubt("a brace form too large to write out")
                out.append((text[:start] + t + t2, live[:start] + l + l2))
        return out

    # ---- one simple command

    def named(self, w, target):
        """Is this word's last path component `target`, or could it be?"""
        if base(w.text) == target:
            return True
        tokens = None if self.soft else unresolved(w)
        return tokens is not None and could(tokens, target)

    def run(self, words, cmd, env):
        words, env, k = self.expand_braces(words), list(env), 0
        if cmd.infile is not None and any(self.named(w, "safe-push.sh")
                                          for w in self.expand_braces([cmd.infile])):
            self.push_named = True
        while k < len(words):
            w = words[k]
            m = ASSIGN.fullmatch(w.text)
            if m:
                env.append((m.group(1), m.group(2)))
                k += 1
            elif w.quoted:
                break
            elif w.text in KEYWORDS:
                k += 1
            elif w.text == "function":
                k += 2
            elif w.text == "coproc":
                k += 2 if len(words) > k + 2 and words[k + 2].text == "{" else 1
            else:
                break
        words = words[k:]
        if not words:
            self.lasting_env(env)
            return
        k = 0
        while k < len(words) and words[k].loose and not words[k].quoted and not words[k].text.strip(DYN):
            k += 1
        if k:
            self.inner(words[k:], cmd, env)     # an empty $x leaves the next word as the program
        word, args = words[0], words[1:]
        self.script(word, args)
        if HELPER_PATH.search(word.text) or (not self.soft and helper_path(word)):
            raise Blocked(5, f"launching a helper ({show(base(word.text))})")
        tokens = None if self.soft else unresolved(word)
        if tokens is not None:
            for name, limit in HARD:
                if could(tokens, name) or could(tokens, name + ".exe"):
                    raise Blocked(limit, f"the program {show(word.text)} is only known when it runs and "
                                         f"could be {name}; write its name out")
            if tokens[0] is not ANY and could(tokens, "git-", start=True):
                raise Blocked(2, f"the program {show(word.text)} could be a git command; write its name out")
            for name in OTHER:
                if could(tokens, name):
                    self.program(name, args, cmd, env)
        self.program(base(word.text), args, cmd, env)
        if any(self.named(a, "safe-push.sh") for a in args):
            self.push_named = True

    def program(self, name, args, cmd, env):
        """The rules for one program, by name."""
        if name in HELPERS:
            raise Blocked(5, f"launching a helper ({show(name)})")
        if name in SENDERS:
            raise Blocked(4, f"{show(name)} can send to an outside host")
        if name == "git":
            self.git([a.text for a in args], env)
        elif name.startswith("git-"):
            self.git([name[4:]] + [a.text for a in args], env)
        elif name in SHELLS:
            self.shell(args, cmd)
        elif name in ("source", "."):
            self.script_or_stdin(args[1:] if args and args[0].text == "--" else args, cmd)
        elif name == "eval":
            if args and args[0].text == "--":
                args = args[1:]
            self.shell_text(" ".join(a.text for a in args))
        elif name == "trap":
            self.scan(next((a.text for a in args if not a.text.startswith("-")), ""))
        elif name in WRAPPERS:
            self.wrapper(name, args, cmd, env)
        elif name in LOOSE:
            self.loose(args, cmd, env)
        elif name == "find":
            self.find(args, cmd, env)
        elif PYTHON.fullmatch(name):
            self.python(args)
        elif name in ("npx", "bunx", "pnpx"):
            self.package_runner(args, cmd, env)
        elif name in ("npm", "pnpm", "yarn", "bun"):
            k = next((k for k, a in enumerate(args) if a.text in ("exec", "x", "dlx")), None)
            if k is not None:
                self.package_runner(args[k + 1:], cmd, env)
        elif name in ("node", "deno"):
            script = next((a for a in args if not a.text.startswith("-")), Word())
            if any(HELPER_PATH.search(a.text) for a in args) or (not self.soft and (
                    helper_path(script) or (unresolved(script) is not None and any(
                        self.named(script, n) for n in ("cli.js", "claude", "codex"))))):
                raise Blocked(5, "launching a helper through node")
        elif name == "curl":
            self.curl([a.text for a in args])
        elif name == "wget":
            self.wget([a.text for a in args])
        elif name == "rsync":
            self.rsync([a.text for a in args])
        elif name in ("export", "declare", "typeset", "readonly", "local"):
            self.lasting_env([m.groups() for m in (ASSIGN.fullmatch(a.text) for a in args) if m])
        elif name in ("echo", "printf"):
            texts = [ansi(a.text) for a in args if not re.fullmatch(r"-[neE]+", a.text)]
            for t in [" ".join(texts)] + (texts if name == "printf" else []):
                self.data.append({"quoted": True, "body": t})

    def script(self, word, args, python=False):
        """G2: the repository's own commit and push tools. (Python cannot run safe-push.sh, so
        there a bare $x is not refused for that name.)"""
        sure = base(word.text) in ("safe-push.sh", "commit_check.py")
        vague = f"{show(word.text)} is only known when it runs and could be %s; write the path out"
        if base(word.text) == "safe-push.sh" or (
                self.named(word, "safe-push.sh") and not (python and DYN in word.text)):
            raise Blocked(2, "scripts/safe-push.sh pushes" if sure else vague % "scripts/safe-push.sh")
        if self.named(word, "commit_check.py"):
            mode = next((a for a in args if not a.text.startswith("-")), Word())
            # An unquoted $x can hold the path and the word `commit` both.
            if DYN in mode.text or self.named(mode, "commit") or (not sure and word.loose):
                raise Blocked(2, "commit_check.py commit makes a commit" if sure
                              else vague % "commit_check.py commit")

    def lasting_env(self, env):
        for k, v in env:
            if GIT_ENV.fullmatch(k) and v not in HARMLESS:
                raise Blocked(2, f"{k} can make a git read run a program or write a file")

    def shell(self, args, cmd):
        # Each `o` in a cluster takes a word (bash -oc pipefail '...'), and bash reads -norc as
        # --norc. Where the options can be read two ways, both are followed.
        todo, seen = [(0, False)], set()
        while todo:
            k, body = state = todo.pop()
            if state in seen:
                continue
            seen.add(state)
            t = args[k].text if k < len(args) else ""
            if t in ("--", "-"):
                k += 1
            elif len(t) > 1 and t[0] in "-+":
                long = t.lstrip("-") in BASH_LONG
                if long or t.startswith("--"):
                    todo.append((k + 1 + (t.lstrip("-") in ("rcfile", "init-file")), body))
                if not t.startswith("--"):
                    if t[0] == "-" and "s" in t:
                        self.shell_stdin(cmd)
                    ways = {body or (t[0] == "-" and "c" in t)} | ({True} if DYN in t else set())
                    for step in {2 if t[-1] in "oO" else 1, 1 + t.count("o") + t.count("O")}:
                        todo += [(k + step, way) for way in ways]
                continue
            rest = args[k:]
            if not body:
                self.script_or_stdin(rest, cmd)
            elif rest:
                self.shell_text(rest[0].text)

    def shell_text(self, text):
        """The body of `bash -c` or `eval`."""
        if text.lstrip().startswith(DYN):       # "$(cat <<EOF ...)": the program is that text
            self.stdin_shell = True
        self.scan(text)

    def script_or_stdin(self, args, cmd):
        if not args or args[0].text in ("-", "/dev/stdin", "/dev/fd/0"):
            self.shell_stdin(cmd)
        else:
            if args[0].proc:                    # bash <(echo ...): the text is the script
                self.stdin_shell = True
            self.script(args[0], args[1:])

    def shell_stdin(self, cmd):
        for doc in cmd.here:
            self.scan(self.body(doc))
        if cmd.infile is not None:
            for w in self.expand_braces([cmd.infile]):
                self.script(w, [])
            self.stdin_shell = self.stdin_shell or cmd.infile.proc
        elif not cmd.here:
            self.stdin_shell = True

    def wrapper(self, name, args, cmd, env):
        given = len(args)
        if name == "xargs":
            for k, a in enumerate(args):
                m = re.fullmatch(r"-[^-I]*I(.*)|-[^-i]*i(.*)|--replace(?:=(.*))?", a.text, re.S)
                if m:
                    mark = m[1] or m[2] or m[3] or (
                        args[k + 1].text if m[1] == "" and k + 1 < given else "{}")
                    args = args[:k + 1] + [fill(x, mark) for x in args[k + 1:]]
            more = Word(DYN)                            # the words it will append
            more.loose = True
            args = args + [more]
        if name == "command" and args and re.fullmatch(r"-p?[vV]+", args[0].text):
            return                                      # `command -v x` only looks x up
        if name == "env":
            for k, a in enumerate(args):
                m = re.fullmatch(r"(?:-[i0v]*S|--split-string=?)(.*)", a.text, re.S)
                if m:
                    self.scan(" ".join([m.group(1)] + [x.text for x in args[k + 1:]]))
        short, flags, long, lflags, before = WRAPPERS[name]
        for k in self.starts(args, short, flags, long.split(), lflags.split()):
            if name != "xargs" or k < given:            # `xargs` alone runs echo
                self.inner(args[k + before:], cmd, env)

    @staticmethod
    def starts(args, short, flags, long, lflags):
        """Every index at which the wrapped command could begin."""
        todo, seen, found = [0], set(), set()
        while todo:
            k = todo.pop()
            if k in seen or k >= len(args):
                continue
            seen.add(k)
            t = args[k].text
            if t == "--":
                found.add(k + 1)
            elif t.startswith("--"):
                if "=" in t or t in lflags:
                    todo.append(k + 1)
                elif t in long:
                    todo.append(k + 2)
                else:
                    todo += [k + 1, k + 2]
            elif t.startswith("-"):
                step = [k + 1]
                for j, c in enumerate(t[1:], 2):
                    if c in short:
                        step = [k + 2] if j == len(t) else [k + 1]
                        break
                    if c not in flags:
                        step = [k + 1, k + 2]
                        break
                todo += step
            else:
                found.add(k)
        return sorted(found)

    def loose(self, args, cmd, env):
        for k, a in enumerate(args):
            if re.search(r"\s", a.text):
                self.scan(a.text)
            self.inner(args[k:], cmd, env)

    def find(self, args, cmd, env):
        k = 0
        while k < len(args):
            if args[k].text in ("-exec", "-execdir", "-ok", "-okdir"):
                j = k + 1
                while j < len(args) and args[j].text != ";" and not (
                        args[j].text == "+" and args[j - 1].text == "{}"):
                    j += 1
                self.inner([fill(a, "{}") for a in args[k + 1:j]], cmd, env)
                k = j
            k += 1

    def python(self, args):
        k = 0
        while k < len(args):
            t = args[k].text
            if t == "--check-hash-based-pycs":
                k += 2
            elif t.startswith("--") or t == "-":
                k += 1
            elif t.startswith("-"):
                m = re.match(r"-[^cmWX]*([cmWX])(.*)", t, re.S)
                if not m:
                    k += 1
                    continue
                value = m.group(2)
                if not value:
                    k += 1
                    value = args[k].text if k < len(args) else ""
                k += 1
                if m.group(1) == "c":
                    return
                if m.group(1) == "m":
                    self.script(Word(value.split(".")[-1] + ".py"), args[k:], python=True)
                    return
            else:
                self.script(args[k], args[k + 1:], python=True)
                if args[k].text.strip(DYN):
                    return
                k += 1              # a bare $x could be an option, or nothing: read on

    def package_runner(self, args, cmd, env):
        for a in args:
            t = re.sub(r"(?<=.)@[^/@]*$", "", a.text.split("=", 1)[-1])
            if HELPER_PATH.search(a.text) or base(t) in HELPERS:
                raise Blocked(5, "launching a helper through a package runner")
        self.loose(args, cmd, env)

    # ---- git

    def git(self, args, env):
        k = 0
        while k < len(args) and args[k].startswith("-"):
            t = args[k]
            if t == "-c":
                key, _, value = (args[k + 1] if k + 1 < len(args) else "").partition("=")
                if not (GIT_KEY.fullmatch(key) or (key.lower() == "core.pager" and value in ("", "cat"))):
                    raise Blocked(2, f"git -c {show(key)} is not a setting known to be harmless")
                k += 2
            elif t in GIT_VALUE:
                k += 2
            elif t in GIT_FLAG or t.split("=", 1)[0] in GIT_VALUE - {"-C"}:
                k += 1
            else:
                raise Blocked(2, f"git {show(t)} is not on the read list")
        sub, rest = (args[k], args[k + 1:]) if k < len(args) else ("", [])
        opts = rest[:rest.index("--")] if "--" in rest else rest
        if sub in GIT_PLAIN:
            for t in opts:
                if self.git_option_acts(sub, t):
                    raise Blocked(2, f"git {sub} {show(t)} can write a file or run a program")
        elif sub == "branch":
            self.listing(sub, rest, BRANCH_FLAG)
        elif sub == "tag":
            self.listing(sub, rest, TAG_FLAG)
        elif sub == "remote":
            if any(t not in ("-v", "--verbose") for t in rest):
                raise Blocked(2, "git remote is allowed only as a plain listing")
        elif sub == "config":
            self.config(rest)
        else:
            raise Blocked(2, f"git {show(sub) or '(no subcommand)'} is not on the read list")
        self.lasting_env(env)

    @staticmethod
    def git_option_acts(sub, t):
        if sub == "grep":
            return abbreviates(t, ("--open-files-in-pager",)) or bool(re.match(r"-[^-efABCm]*O", t))
        if sub == "cat-file" and abbreviates(t, ("--filters",)):
            return True
        return (abbreviates(t, ("--output",), 3)
                or (t != "--text" and abbreviates(t, ("--ext-diff", "--textconv"))))

    @staticmethod
    def listing(sub, rest, flag):
        lists = names = False
        k = 0
        while k < len(rest):
            t = rest[k]
            if LIST_FLAG.fullmatch(t) or (sub == "tag" and re.fullmatch(r"-n\d*", t)):
                lists = True
            elif t in ("--sort", "--format"):
                k += 1
            elif t.startswith("-") and not flag.fullmatch(t):
                raise Blocked(2, f"git {sub} {show(t)} is not a listing form")
            elif not t.startswith("-"):
                names = True
            k += 1
        if names and not lists:
            raise Blocked(2, f"git {sub} with a name and no --list can create one")

    @staticmethod
    def config(rest):
        reads, k = False, 0
        while k < len(rest):
            t = rest[k]
            if t in CONFIG_READ:
                reads = True
            elif t in ("-f", "--file", "--type", "--default"):
                k += 1
            elif t.startswith("-") and not CONFIG_FLAG.fullmatch(t):
                raise Blocked(2, f"git config {show(t)} is not a read form")
            k += 1
        if not reads:
            raise Blocked(2, "git config is allowed only with --get, --get-all, --list or -l")

    # ---- sends

    @staticmethod
    def curl(args):
        k = 0
        while k < len(args):
            t = args[k]
            k += 1
            if t.startswith("--expand-"):       # --expand-data is --data with {{variables}}
                t = "--" + t[len("--expand-"):]
                if t not in CURL_SAFE and abbreviates(t, CURL_LONG, 3):
                    raise Blocked(4, f"curl --expand-{show(t[2:].split('=')[0])} can send data")
                continue
            if t.startswith("--"):
                if t in CURL_SAFE or not abbreviates(t, CURL_LONG, 3):
                    continue
                if t in ("--request", "--request=GET", "--request=HEAD"):
                    if "=" in t or (k < len(args) and args[k] in ("GET", "HEAD")):
                        k += "=" not in t
                        continue
                raise Blocked(4, f"curl {show(t.split('=')[0])} can send data")
            if t.startswith("-"):
                for j, c in enumerate(t[1:], 2):
                    if c not in CURL_VALUE:
                        continue
                    value = t[j:]
                    if not value:
                        value = args[k] if k < len(args) else ""
                        k += 1
                    if c in "dFTKQt" or (c == "X" and value not in ("GET", "HEAD")):
                        raise Blocked(4, f"curl -{c} can send data")
                    break
            elif re.match(r"(?!(?:https?|ftps?|file)://)[a-z][a-z0-9+.-]*://", t, re.I):
                raise Blocked(4, "curl with a scheme that is not a web read")

    @staticmethod
    def wget(args):
        for t in args:
            if t.startswith("--"):
                if abbreviates(t, WGET_LONG, 3):
                    raise Blocked(4, f"wget {show(t.split('=')[0])} can send data")
            elif t.startswith("-"):
                rest = t[1:]
                while rest:
                    if rest[0] == "e":
                        raise Blocked(4, "wget -e can set a send option")
                    if rest[0] in "aiBtOTwQPUlARDIXo":
                        break
                    rest = rest[2:] if rest[0] == "n" else rest[1:]

    @staticmethod
    def rsync(args):
        for t in args:
            if t.startswith("--files-from="):
                t = t.split("=", 1)[1]
            if not t.startswith("-") and (t.startswith(DYN) or re.match(r"[^/]*:", t)):
                raise Blocked(4, "rsync with a remote (or unknown) host")


# ---------------------------------------------------------------- the hook

def decide(raw):
    """(exit code, message) for one hook input."""
    data = json.loads(raw)
    if not isinstance(data, dict) or not isinstance(data.get("tool_name"), str):
        raise Doubt("the hook input names no tool")
    if data["tool_name"] != "Bash":
        return 0, ""
    tool_input = data.get("tool_input")
    command = tool_input.get("command") if isinstance(tool_input, dict) else None
    if not isinstance(command, str) or not command.strip():
        raise Doubt("the hook input holds no command")
    if DYN in command:
        raise Doubt("the command holds a NUL byte")
    if command.strip() == SELFCHECK:
        return 2, "shadow guard is active (self-check)"
    try:
        Guard().check(command)
    except Blocked as b:
        return 2, f"shadow guard BLOCKED (limit {b.limit} on the shadow page): {b.what}.\n{ENDING}"
    return 0, ""


def out_of_time(*_):
    """P2. Leaves at once, so nothing above can go on working or turn this into an allow."""
    os.write(2, ("shadow guard FAILED to read this command (it ran out of time and could not "
                 f"finish); refused.\n{ENDING}\n").encode())
    os._exit(2)


def main():
    try:
        signal.signal(signal.SIGALRM, out_of_time)
        signal.setitimer(signal.ITIMER_REAL, SECONDS)
        raw = sys.stdin.buffer.read(MAX_INPUT + 1)
        if len(raw) > MAX_INPUT:
            raise Doubt("the command is too long to finish")
        code, message = decide(raw)
    except BaseException as e:      # doubt blocks: nothing may leave here as an allow
        why = str(e) if isinstance(e, Doubt) else type(e).__name__
        code, message = 2, f"shadow guard FAILED to read this command ({why}); refused.\n{ENDING}"
    if message:
        try:
            sys.stderr.write(message.encode("ascii", "replace").decode() + "\n")
        except Exception:
            pass
    return code


if __name__ == "__main__":
    sys.exit(main())
