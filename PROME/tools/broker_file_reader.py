#!/usr/bin/env python3
"""broker_file_reader.py — read Fidelity's downloaded positions file (and, optionally, its activity file) from the
fixed folder OUTSIDE the repository and write the transcription `/reconcile` step 1 asks for.

WQ-717 part 2 (Will 2026-11-17), DOCKET line 1194. Acceptance: PROME/tools/tests/ACCEPTANCE_broker_file_reader_2026-12-04.md.

It READS. It never reconciles, never edits FORGE/STATUS.md, never copies a raw file, never contacts a broker.
The account number leaves this program as its last four only (the repository is public; WQ-455).

  python3 PROME/tools/broker_file_reader.py --check            # parse and verify, write nothing
  python3 PROME/tools/broker_file_reader.py                    # write PROME/data/<as-of>_broker-file-TRANSCRIPTION.md
  options: --dir DIR · --positions NAME · --activity NAME · --no-activity · --out PATH

Exit: 0 read and tied · 1 an arithmetic check failed, nothing written · 2 stopped (layout, cell, privacy, folder, any error).
"""
import argparse
import csv
import datetime
import io
import os
import re
import sys
from decimal import Decimal
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
MACHINE_LOCAL = REPO / 'PROME' / 'MACHINE_LOCAL.md'
FOLDER_ROW = '| **Broker downloads folder**'
POS_PATTERNS = ('Portfolio_Positions_*.csv',)
ACT_PATTERNS = ('History_for_Account_*.csv', 'Accounts_History*.csv')

# Known positions layouts (column NAMES; order is not relied on). Extend knowingly, never loosen.
POS_LAYOUTS = [
    ('Account Number', 'Account Name', 'Sleeve Name', 'Symbol', 'Description', 'Quantity', 'Last Price',
     'Last Price Change', 'Current Value', "Today's Gain/Loss Dollar", "Today's Gain/Loss Percent",
     'Total Gain/Loss Dollar', 'Total Gain/Loss Percent', 'Percent Of Account', 'Cost Basis Total',
     'Average Cost Basis', 'Type'),   # the May 2026 file
]
# Activity: no sample in the repository (see the acceptance file). Columns are matched by name.
ACT_REQUIRED = {'Run Date', 'Action', 'Symbol', 'Quantity'}
ACT_AMOUNT = ('Amount ($)', 'Amount')
ACT_KNOWN = ACT_REQUIRED | set(ACT_AMOUNT) | {
    'Account', 'Account Number', 'Description', 'Type', 'Price ($)', 'Price', 'Commission ($)', 'Commission',
    'Fees ($)', 'Fees', 'Accrued Interest ($)', 'Accrued Interest', 'Cash Balance ($)', 'Cash Balance',
    'Settlement Date', 'Exchange Quantity', 'Exchange Currency', 'Currency', 'Exchange Rate'}
MONTHS = {m: i for i, m in enumerate(
    ('JAN', 'FEB', 'MAR', 'APR', 'MAY', 'JUN', 'JUL', 'AUG', 'SEP', 'OCT', 'NOV', 'DEC'), 1)}
NOT_GIVEN = ('', '--', 'n/a', 'N/A')
CENT = Decimal('0.01')
ACCT_SHAPE = re.compile(r'^[A-Za-z]?\d{6,}$')
US_DATE = re.compile(r'(\d{1,2})/(\d{1,2})/(\d{4})')
# A money or number cell, whole: optional brackets (a negative), optional sign, optional dollar sign, then digits
# with thousands commas in threes or none at all. Anything else is not a number: no guessing at "1,00" or "(5".
MONEY = re.compile(r'(?P<open>\()?(?P<sign>[+-])?\$?(?P<num>(?:[1-9]\d{0,2}(?:,\d{3})+|\d+)(?:\.\d+)?|\.\d+)(?P<close>\))?')
# Repair 3 (WQ-838 A): NO free-text cell is ever written. What is written comes from closed shapes only.
DATE_WORD = re.compile(r'(?:\d{4}-\d{1,2}-\d{1,2}|\d{1,2}[/-]\d{1,2}[/-]\d{2,4})')
PLAIN_SYMBOL = re.compile(r'[A-Z]{1,6}(?:[./-][A-Z]{1,2})?')        # letters only: no digit can ride in a symbol
CASH_SYMBOL = re.compile(r'[A-Z]{1,8}\*{0,2}')
OPTION_SYMBOL = re.compile(r'-([A-Z]{1,6})(\d{2})(\d{2})(\d{2})([PC])(\d{1,5}(?:\.\d{1,3})?)')
OPTION_DESC = re.compile(r'([A-Z]{1,6}) ([A-Z]{3}) (\d{1,2}) (\d{4}) \$(\d{1,5}(?:\.\d{1,3})?) (PUT|CALL)')
PERCENT = re.compile(r'[+-]?\d{1,4}(?:\.\d{1,2})?%')
CLOCK = re.compile(r'([0-9]{1,2}):([0-9]{2})(?::([0-9]{2}))?(?: ?([AaPp])\.?[Mm]\.?)?(?: ET)?')
ACCT_CELL = re.compile(r'[A-Za-z]{0,3}[0-9]{4,12}')      # an account-number cell: nothing else is accepted
TYPES = {'': '', 'cash': 'Cash', 'margin': 'Margin'}     # the Type cell is one of these, written in this spelling
# The Action cell is never written; its CLASS is, from this fixed list, by how the cell begins.
ACTION_CLASSES = (('YOU BOUGHT', 'BOUGHT'), ('YOU SOLD', 'SOLD'), ('DIVIDEND', 'DIVIDEND'), ('REINVESTMENT', 'REINVESTMENT'),
                  ('INTEREST', 'INTEREST'), ('EXPIRED', 'EXPIRED'), ('ASSIGNED', 'ASSIGNED'), ('EXERCISED', 'EXERCISED'),
                  ('TRANSFER', 'TRANSFER'), ('ELECTRONIC FUNDS TRANSFER', 'TRANSFER'), ('FEE', 'FEE'))
CONTROL = re.compile(r'[\x00-\x1f\x7f\x85  ]')
EDGE = '().,;:#"\'*'


class Stop(Exception):
    """The run cannot continue without guessing. Exit 2."""


def alnum(s):
    return re.sub(r'[^A-Za-z0-9]', '', s)


def last4(token):
    if not ACCT_CELL.fullmatch(token):
        raise Stop('an account-number cell is not in the known shape; not written')
    return '•' + token[-4:]


def no_shared_last_four(tokens, label):
    seen = {}
    for t in sorted(tokens):
        if seen.setdefault(last4(t), t) != t:
            raise Stop(f'{label}: two accounts share the same last four; the reader cannot tell them apart')


def account_shaped(word):
    core = word.strip(EDGE)
    return bool(core) and not DATE_WORD.fullmatch(core) and bool(ACCT_SHAPE.match(core.replace('-', '')))


def real_date(cell, what, where):
    """ISO text of a US-style date cell that is a real calendar date; anything else stops."""
    m = US_DATE.fullmatch(cell.strip())
    try:
        if not m:
            raise ValueError
        return datetime.date(int(m.group(3)), int(m.group(1)), int(m.group(2))).isoformat()
    except ValueError:
        raise Stop(f'{where}: cell "{what}" is not a calendar date')


def action_class(cell):
    s = cell.strip().upper()
    return next((cls for start, cls in ACTION_CLASSES if s.startswith(start)), 'OTHER')


def money(cell, what, where, required=True):
    """Decimal from a broker money or number cell; None when the file gives none and it is not required."""
    s = cell.strip()
    if s in NOT_GIVEN:
        if required:
            raise Stop(f'{where}: required cell "{what}" is blank')
        return None
    m = MONEY.fullmatch(s)               # plain decimals only: no NaN, Infinity, exponent, lone bracket or odd comma
    if not m or bool(m.group('open')) != bool(m.group('close')) or (m.group('open') and m.group('sign')):
        raise Stop(f'{where}: cell "{what}" is not a number')
    v = Decimal(m.group('num').replace(',', ''))
    return -v if (m.group('open') or m.group('sign') == '-') else v


def percent(cell, what, where):
    s = cell.strip()
    if s in NOT_GIVEN:
        return 'not given'
    if not PERCENT.fullmatch(s):
        raise Stop(f'{where}: cell "{what}" is not a percentage in the known shape')
    return s


def typed(cell, pattern, what, where):
    s = cell.strip()
    if not re.fullmatch(pattern, s):
        raise Stop(f'{where}: cell "{what}" is not in the known shape')
    return s


def fmt(v, dollars=True, sign=False):
    if v is None:
        return 'not given'
    q = v.quantize(CENT) if dollars and v.as_tuple().exponent > -2 else v   # never rounded: every digit the file gives
    s = f'{abs(q):,f}'
    pre = '−' if q < 0 else ('+' if sign and q > 0 else '')
    return f'{pre}${s}' if dollars else f'{pre}{s}'


def read_text(path):
    try:
        return path.read_bytes().decode('utf-8-sig')
    except UnicodeDecodeError:
        raise Stop('a broker file is not UTF-8 text')


def table_block(text, first_header_cell, label):
    """Header, data rows and footer cells of a Fidelity CSV, parsed as ONE csv text (a quoted cell may span lines).
    Data ends at the first blank record. Every record after it must be a single-cell footer line: data that
    follows a blank line stops the run, it is never skipped."""
    try:
        records = list(csv.reader(io.StringIO(text, newline='')))
    except csv.Error:
        raise Stop(f'{label}: not readable as CSV')
    blank = [not any(c.strip() for c in r) for r in records]
    start = next((i for i, b in enumerate(blank) if not b), None)
    if start is None:
        raise Stop(f'{label}: the file is empty')
    header = [h.strip() for h in records[start]]
    while header and header[-1] == '':
        header.pop()
    if not header or header[0] != first_header_cell:
        raise Stop(f'{label}: the first line is not the expected header (it should start with "{first_header_cell}")')
    if len(set(header)) != len(header):
        raise Stop(f'{label}: a column name appears twice')
    end = next((i for i in range(start + 1, len(records)) if blank[i]), len(records))
    data = []
    for n, r in enumerate(records[start + 1:end], 1):
        if len(r) == len(header) + 1 and r[-1].strip() == '':
            r = r[:-1]
        if len(r) != len(header):
            raise Stop(f'{label} row {n}: {len(r)} fields where the header has {len(header)}')
        if any(CONTROL.search(c) for c in r):
            raise Stop(f'{label} row {n}: a cell holds a line break or a control character')
        if any(ord(ch) > 126 for c in r for ch in c):
            raise Stop(f'{label} row {n}: a cell holds a character outside plain ASCII (a look-alike digit or '
                       'letter cannot be told from a real one); not written')
        data.append(dict(zip(header, r)))
    footer = []
    for r in records[end:]:
        cells = [c for c in r if c.strip()]
        if len(cells) > 1:
            raise Stop(f'{label}: a line after the first blank line is not a footer line; data after a blank '
                       'line is never skipped')
        footer += cells
    return header, data, footer


def option_parts(symbol, where):
    """(underlying, expiry, P or C, strike text) from a strict option code; the expiry must be a real date."""
    m = OPTION_SYMBOL.fullmatch(symbol)
    if not m:
        raise Stop(f'{where}: an option symbol that is not in the known shape')
    try:
        exp = datetime.date(2000 + int(m.group(2)), int(m.group(3)), int(m.group(4)))
    except ValueError:
        raise Stop(f'{where}: an option expiry that is not a date')
    return m.group(1), exp, m.group(5), m.group(6)


def parse_option(symbol, desc, where):
    under, exp_s, pc, strike = option_parts(symbol, where)
    md = OPTION_DESC.fullmatch(desc)
    if not md or md.group(2) not in MONTHS:
        raise Stop(f'{where}: an option row whose description is not in the known shape')
    try:
        exp_d = datetime.date(int(md.group(4)), MONTHS[md.group(2)], int(md.group(3)))
    except ValueError:
        raise Stop(f'{where}: an option expiry that is not a date')
    if not (under == md.group(1) and exp_s == exp_d and pc == md.group(6)[0] and Decimal(strike) == Decimal(md.group(5))):
        raise Stop(f'{where}: the option symbol and its description disagree')
    return under, exp_d, strike, pc


def read_positions(path, tokens=()):
    label = 'positions file'
    header, data, footer = table_block(read_text(path), 'Account Number', label)
    if not any(set(header) == set(k) for k in POS_LAYOUTS):
        known = set(POS_LAYOUTS[0])
        raise Stop(f'{label}: the header is not a known layout; missing {sorted(known - set(header))}, '
                   f'and {len(set(header) - known)} column(s) the reader does not know (their names are not printed)')
    stamp = None
    for l in footer:
        m = re.search(r'Date downloaded\s+([A-Za-z]{3})-([0-9]{2})-([0-9]{4})\s+(.*?)\s*$', l)
        if m and m.group(1).upper() in MONTHS:
            if stamp is not None:
                raise Stop(f'{label}: more than one "Date downloaded" line')
            c = CLOCK.fullmatch(m.group(4).strip())
            if not c or int(c.group(2)) > 59 or int(c.group(3) or 0) > 59 or not (
                    1 <= int(c.group(1)) <= 12 if c.group(4) else int(c.group(1)) <= 23):
                raise Stop(f'{label}: the "Date downloaded" line is not in the known shape')
            clock = (f'{int(c.group(1))}:{c.group(2)}' + (f':{c.group(3)}' if c.group(3) else '')
                     + (f' {c.group(4).lower()}.m.' if c.group(4) else '') + ' ET')
            try:
                stamp = (datetime.date(int(m.group(3)), MONTHS[m.group(1).upper()], int(m.group(2))), clock)
            except ValueError:
                raise Stop(f'{label}: the "Date downloaded" line does not hold a calendar date')
    if stamp is None:
        raise Stop(f'{label}: no "Date downloaded" line, so the as-of is unknown')
    if not data:
        raise Stop(f'{label}: no data rows')
    tokens = set(tokens) | {d['Account Number'].strip() for d in data}
    accounts, order = {}, []
    for n, d in enumerate(data, 1):
        where = f'{label} row {n}'
        acct = d['Account Number'].strip()
        if not acct:
            raise Stop(f'{where}: no account number')
        if acct not in accounts:                 # the Account Name cell is free text: never read into the output
            accounts[acct] = {'rows': []}
            order.append(acct)
        raw_sym, raw_desc = d['Symbol'].strip(), d['Description'].strip()
        if d['Type'].strip().lower() not in TYPES:
            raise Stop(f'{where}: the Type cell is not blank, Cash or Margin; not written')
        row = {'n': n, 'type': TYPES[d['Type'].strip().lower()],
               'value': money(d['Current Value'], 'Current Value', where),
               'pct': percent(d['Percent Of Account'], 'Percent Of Account', where)}
        if raw_sym.lower() == 'pending activity':
            row.update(kind='pending', symbol='Pending activity')
        elif d['Quantity'].strip() == '' and d['Last Price'].strip() == '':
            if not raw_desc.upper().startswith('HELD IN '):
                raise Stop(f'{where}: no quantity and no price, and not a known cash line')
            row.update(kind='cash', symbol=typed(raw_sym, CASH_SYMBOL.pattern, 'Symbol', where))
        else:
            row['kind'] = 'holding'
            row['qty'] = money(d['Quantity'], 'Quantity', where)
            row['last'] = money(d['Last Price'], 'Last Price', where)
            row['today'] = money(d["Today's Gain/Loss Dollar"], "Today's Gain/Loss Dollar", where, required=False)
            row['total'] = money(d['Total Gain/Loss Dollar'], 'Total Gain/Loss Dollar', where, required=False)
            row['total_pct'] = percent(d['Total Gain/Loss Percent'], 'Total Gain/Loss Percent', where)
            row['basis'] = money(d['Cost Basis Total'], 'Cost Basis Total', where, required=False)
            row['avg'] = money(d['Average Cost Basis'], 'Average Cost Basis', where, required=False)
            row['option'] = raw_sym.startswith('-')
            if row['option']:
                row['under'], row['expiry'], row['strike'], row['pc'] = parse_option(raw_sym, raw_desc, where)
                row['symbol'] = row['under']         # the raw option code is not written; its parts are
            else:
                row['symbol'] = typed(raw_sym, PLAIN_SYMBOL.pattern, 'Symbol', where)
        accounts[acct]['rows'].append(row)
    no_shared_last_four(order, label)
    for acct in order:
        accounts[acct]['mask'] = last4(acct)
    if sum(len(a['rows']) for a in accounts.values()) != len(data):
        raise Stop(f'{label}: rows read and rows kept differ')
    return {'stamp': stamp, 'accounts': accounts, 'order': order, 'rows': len(data),
            'tokens': tokens}


def check_positions(pos):
    """Arithmetic to the cent. Returns (lines for the table, list of failures)."""
    out, bad = [], []
    for acct in pos['order']:
        a = pos['accounts'][acct]
        hold = [r for r in a['rows'] if r['kind'] == 'holding']
        v_ok = [r for r in hold if (r['last'] * r['qty'] * (100 if r['option'] else 1)).quantize(CENT) == r['value']]
        g_set = [r for r in hold if r['total'] is not None and r['basis'] is not None]
        g_ok = [r for r in g_set if r['value'] - r['basis'] == r['total']]
        for r in hold:
            if r not in v_ok:
                times = ' × 100' if r['option'] else ''
                bad.append(f"{a['mask']} row {r['n']} {r['symbol']}: value is not last × quantity{times}")
        for r in g_set:
            if r not in g_ok:
                bad.append(f"{a['mask']} row {r['n']} {r['symbol']}: total gain is not value − basis")
        tot = {k: sum((r['value'] for r in a['rows'] if r['kind'] == k), Decimal(0))
               for k in ('holding', 'cash', 'pending')}
        a['totals'] = tot
        a['total'] = sum(tot.values(), Decimal(0))
        if a['total'] != sum((r['value'] for r in a['rows']), Decimal(0)):
            bad.append(f"{a['mask']}: the three subtotals do not add to the sum of every row")
        out.append((a['mask'], f'value = last × quantity × (100 if option), {len(hold)} holdings',
                    f'{len(v_ok)} of {len(hold)} exact'))
        out.append((a['mask'], f'total gain = value − basis, {len(g_set)} holdings that give both',
                    f'{len(g_ok)} of {len(g_set)} exact'
                    + (f'; {len(hold) - len(g_set)} give no basis or no gain' if len(hold) != len(g_set) else '')))
        out.append((a['mask'], f"account total = sum of Current Value, {len(a['rows'])} rows",
                    f"{fmt(a['total'])} = holdings {fmt(tot['holding'])} + cash {fmt(tot['cash'])} "
                    f"+ pending {fmt(tot['pending'])}"))
    return out, bad


def read_activity(path, tokens):
    label = 'activity file'
    header, data, _ = table_block(read_text(path), 'Run Date', label)
    unknown = set(header) - ACT_KNOWN
    amount_col = next((c for c in ACT_AMOUNT if c in header), None)
    missing = ACT_REQUIRED - set(header)
    if unknown or missing or amount_col is None:
        raise Stop(f'{label}: the header is not a known layout; missing '
                   f'{sorted(missing) + ([] if amount_col else ["Amount"])}, and {len(unknown)} column(s) the reader '
                   'does not know (their names are not printed)')

    def col(d, *names):
        for nm in names:
            if nm in d:
                return d[nm]
        return ''
    tokens = set(tokens) | {d.get('Account Number', '').strip() for d in data} - {''}
    rows = []
    for n, d in enumerate(data, 1):
        where = f'{label} row {n}'
        acct = d.get('Account Number', '').strip()
        sym = d['Symbol'].strip()
        if sym.startswith('-'):
            under, exp, pc, strike = option_parts(sym, where)
            sym = f'{under} {exp.isoformat()} {pc} {strike}'
        elif sym and not PLAIN_SYMBOL.fullmatch(sym) and not CASH_SYMBOL.fullmatch(sym):
            raise Stop(f'{where}: the symbol cell is not in the known shape; not written')
        settle = d.get('Settlement Date', '').strip()
        rows.append({
            'n': n, 'date': real_date(d['Run Date'], 'Run Date', where),
            'acct': last4(acct) if acct else 'not given',      # the Account cell is free text: never written
            'action': action_class(d['Action']),               # a class from a fixed list, never the cell's words
            'symbol': sym,
            'qty': money(d['Quantity'], 'Quantity', where, required=False),
            'price': money(col(d, 'Price ($)', 'Price'), 'Price', where, required=False),
            'fees': money(col(d, 'Fees ($)', 'Fees'), 'Fees', where, required=False),
            'comm': money(col(d, 'Commission ($)', 'Commission'), 'Commission', where, required=False),
            'amount': money(d[amount_col], 'Amount', where, required=False),
            'bal': money(col(d, 'Cash Balance ($)', 'Cash Balance'), 'Cash Balance', where, required=False),
            'settle': real_date(settle, 'Settlement Date', where) if settle else 'not given'})
    if len(rows) != len(data):
        raise Stop(f'{label}: rows read and rows kept differ')
    return {'rows': rows, 'tokens': tokens, 'accts': {d.get('Account Number', '').strip() for d in data} - {''}, 'has_bal': any(r['bal'] is not None for r in rows)}


def check_activity(act):
    out, breaks = [], []
    by = {}
    for r in act['rows']:
        by.setdefault(r['acct'], []).append(r)
    for acct, rs in by.items():
        blank = sum(1 for r in rs if r['amount'] is None)
        total = sum((r['amount'] for r in rs if r['amount'] is not None), Decimal(0))
        out.append((acct, f'activity rows {len(rs)}, of which {blank} give no amount', f'sum of amounts {fmt(total, sign=True)}'))
        if act['has_bal']:
            pairs = ties = 0
            for newer, older in zip(rs, rs[1:]):
                if newer['bal'] is None or older['bal'] is None or newer['amount'] is None:
                    continue
                pairs += 1
                if older['bal'] + newer['amount'] == newer['bal']:
                    ties += 1
                else:
                    breaks.append(f"{acct} row {newer['n']} ({newer['date']}): balance does not follow from the row below")
            out.append((acct, 'cash balance walk, row to row (file order, newest first)', f'{ties} of {pairs} pairs tie'))
    return out, breaks


def render(pos, pos_checks, act, act_checks, act_breaks):
    d, clock = pos['stamp']
    L = [f'# Fidelity broker files, downloaded {d.isoformat()}: cells read by `PROME/tools/broker_file_reader.py`', '',
         '**Written by the reader, unedited.** Stamp: the commit that adds this file. This is the transcription '
         '`/reconcile` step 1 asks for; it is not a reconcile, and deltas against the mirror are not in it.', '',
         '## ① Source', '',
         f"- **Positions file:** one `Portfolio_Positions_*.csv` file, {pos['rows']} data rows, read from the broker downloads "
         'folder outside the repository (`PROME/MACHINE_LOCAL.md` § Inventory). The raw file is not copied anywhere.',
         f'- **As-of:** the file\'s own line, "Date downloaded {d.strftime("%b-%d-%Y")} {clock}". Marks are the '
         "broker's at that download; whether that is a close or intraday is read from the clock, not assumed.",
         '- **Accounts:** ' + ' · '.join(pos['accounts'][a]['mask'] for a in pos['order'])
         + ' (last four only; account names are not read).',
         '- **Activity file:** ' + (f"one activity file, {len(act['rows'])} rows, of which "
                                    f"{sum(1 for r in act['rows'] if r['action'] == 'OTHER')} have an action outside the "
                                    'known classes (shown as OTHER).' if act else 'no activity file supplied.'),
         '- **"not given"** in a cell means the file leaves it blank or writes `--` or `n/a`; it is never a zero.',
         '- **No free text is written.** Descriptions, account names, action wording and file names are left in the '
         'broker file. A symbol is letters only; an option is shown as underlying, expiry, P or C and strike; an '
         'activity action is shown as a class from a fixed list. Dollar cells carry every decimal the file gives.',
         '']
    for acct in pos['order']:
        a = pos['accounts'][acct]
        L += [f"## ② Cells: account {a['mask']}", '',
              '| Row | Symbol | Expiry | P/C | Strike | Qty | Last | Today $ | Total G/L $ | Total G/L % | Value | Avg cost | Basis | % of account | Type |',
              '|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|']
        for r in a['rows']:
            if r['kind'] == 'holding':
                exp, pc, strike = (r['expiry'].isoformat(), r['pc'][0], r['strike']) if r['option'] else ('', '', '')
                L.append(f"| {r['n']} | {r['symbol']} | {exp} | {pc} | {strike} | {fmt(r['qty'], dollars=False)} | {fmt(r['last'])} "
                         f"| {fmt(r['today'], sign=True)} | {fmt(r['total'], sign=True)} | {r['total_pct']} | {fmt(r['value'])} "
                         f"| {fmt(r['avg'])} | {fmt(r['basis'])} | {r['pct']} | {r['type']} |")
            else:
                name = 'CASH' if r['kind'] == 'cash' else 'PENDING ACTIVITY'
                L.append(f"| {r['n']} | {name}: {r['symbol']} |  |  |  |  |  |  |  |  | {fmt(r['value'])} |  |  | {r['pct']} | {r['type']} |")
        L += ['', f"**Account total {fmt(a['total'])}** = holdings {fmt(a['totals']['holding'])} + cash "
              f"{fmt(a['totals']['cash'])} + pending {fmt(a['totals']['pending'])} ({len(a['rows'])} rows).", '']
    L += ['## ③ Arithmetic (by the reader, Decimal, to the cent)', '', '| Account | Check | Result |', '|---|---|---|']
    L += [f'| {m} | {c} | {r} |' for m, c, r in pos_checks + (act_checks or [])]
    L.append('')
    if act:
        L += ['## ④ Activity, as the file gives it (file order)', '',
              '| Row | Run date | Account | Action class | Symbol | Qty | Price | Commission | Fees | Amount | Cash balance | Settles |',
              '|---|---|---|---|---|---|---|---|---|---|---|---|']
        for r in act['rows']:
            L.append(f"| {r['n']} | {r['date']} | {r['acct']} | {r['action']} | {r['symbol']} "
                     f"| {fmt(r['qty'], dollars=False)} | {fmt(r['price'])} | {fmt(r['comm'])} | {fmt(r['fees'])} "
                     f"| {fmt(r['amount'], sign=True)} | {fmt(r['bal'])} | {r['settle']} |")
        L.append('')
        if act_breaks:
            L += ['**Cash balance walk breaks (listed, not resolved):**', ''] + [f'- {b}' for b in act_breaks] + ['']
    return '\n'.join(L) + '\n'


def privacy_check(text, tokens):
    """Refuse to release text that carries a known account number in ANY separator form, or any account-shaped word.

    Each table cell AND each whole line is stripped to letters and digits before the test, so commas, spaces of
    any kind, dots, dashes, brackets and table pipes inside a number cannot hide it. A false alarm stops the run;
    that is the intended direction."""
    lines = text.split('\n')
    cells = [alnum(c) for line in lines for c in line.split('|')] + [alnum(line) for line in lines]
    digits = [re.sub(r'\D', '', c) for c in cells]      # letters between the digits cannot hide a known number
    for tok in tokens:
        for probe in {alnum(tok), re.sub(r'\D', '', tok)}:
            if len(probe) >= 6 and any(probe in c for c in cells):
                raise Stop('privacy check: an account number is in the output; nothing written')
        d = re.sub(r'\D', '', tok)
        if len(d) >= 6 and any(d in c for c in digits):
            raise Stop('privacy check: the digits of an account number are in the output; nothing written')
    for word in re.split(r'[\s|`]+', text):
        if account_shaped(word):
            raise Stop('privacy check: an account-shaped word is in the output; nothing written')


def build(pos_path, act_path=None):
    """(text, failures, positions). Raises Stop. Neither the text nor a failure line carries an account number."""
    tokens = set()
    for p in (pos_path, act_path):
        if p:
            tokens |= set(re.findall(r'[A-Za-z]?\d{6,}', p.name))
    pos = read_positions(pos_path, tokens)
    tokens |= pos['tokens']
    pos_checks, bad = check_positions(pos)
    act = act_checks = None
    act_breaks = []
    if act_path:
        act = read_activity(act_path, tokens)
        no_shared_last_four(set(pos['order']) | act['accts'], 'the two files together')
        tokens |= act['tokens']
        act_checks, act_breaks = check_activity(act)
        seen = {pos['accounts'][a]['mask'] for a in pos['order']}
        for m in sorted({r['acct'] for r in act['rows']} - seen):
            act_checks.append((m, 'account in the activity file and not in the positions file', 'reported, not dropped'))
    text = render(pos, pos_checks, act, act_checks, act_breaks)
    privacy_check(text + '\n' + '\n'.join(bad), tokens)
    return text, bad, pos


def folder_from_machine_local():
    if not MACHINE_LOCAL.is_file():
        raise Stop('PROME/MACHINE_LOCAL.md not found; pass --dir')
    for line in MACHINE_LOCAL.read_text(encoding='utf-8').splitlines():
        if line.startswith(FOLDER_ROW):
            m = re.search(r'`([^`]+)`', line.split('|')[2])
            if m:
                return Path(m.group(1)).expanduser()
    raise Stop('PROME/MACHINE_LOCAL.md has no "Broker downloads folder" row; pass --dir')


def pick(folder, patterns, named, what):
    if named:
        p = folder / named
        if p.name != named or p.is_symlink() or not p.is_file():
            raise Stop(f'{what}: the named file is not a plain file in the folder')
        return p
    found = sorted({p for pat in patterns for p in folder.glob(pat) if p.is_file() or p.is_symlink()})
    if any(p.is_symlink() for p in found):
        raise Stop(f'{what}: a candidate in the folder is a link, not a file; links are never followed')
    if len(found) > 1:
        raise Stop(f'{what}: {len(found)} candidates in the folder; name one with its option '
                   '(file names are not printed)')
    return found[0] if found else None


def run(a):
    folder = (Path(a.dir).expanduser() if a.dir else folder_from_machine_local()).resolve()
    if not folder.is_dir():
        raise Stop('the broker downloads folder does not exist on this machine')
    if folder == REPO or REPO in folder.parents:
        raise Stop('the broker downloads folder is inside the repository; raw broker files never go there')
    pos_path = pick(folder, POS_PATTERNS, a.positions, 'positions file')
    if pos_path is None:
        raise Stop('no positions file (Portfolio_Positions_*.csv) in the folder')
    act_path = None if a.no_activity else pick(folder, ACT_PATTERNS, a.activity, 'activity file')
    text, bad, pos = build(pos_path, act_path)
    d = pos['stamp'][0]
    summary = ' · '.join(f"{pos['accounts'][x]['mask']} total {fmt(pos['accounts'][x]['total'])}" for x in pos['order'])
    tail = f'{pos["rows"]} position rows, as-of {d.isoformat()}, {summary}; activity {"read" if act_path else "not supplied"}'
    if bad:
        print('BROKER-FILE-READER ❌ arithmetic does not tie; nothing written:', file=sys.stderr)
        for b in bad:
            print('  ' + b, file=sys.stderr)
        return 1
    if a.check:
        print(f'BROKER-FILE-READER ✓ check only: {tail}; nothing written')
        return 0
    out = Path(a.out) if a.out else REPO / 'PROME' / 'data' / f'{d.isoformat()}_broker-file-TRANSCRIPTION.md'
    if out.exists() or out.is_symlink():
        raise Stop('the output file exists; never overwritten')
    if not out.parent.is_dir():
        raise Stop('the output folder does not exist')
    with open(out, 'x', encoding='utf-8', newline='') as f:
        f.write(text)
    print(f'BROKER-FILE-READER ✓ wrote the transcription: {tail}')
    return 0


# WITHHELD 2026-12-04: three independent reads each found blocking defects (the last: five). The tool refuses
# to run until Will rules on a further repair and read (WILL_QUEUE 838). The test suite sets the variable below;
# nothing else may. Record: PROME/tools/tests/ACCEPTANCE_broker_file_reader_2026-12-04.md.
WITHHELD_ENV = 'BROKER_FILE_READER_UNDER_TEST'
WITHHELD = ('BROKER-FILE-READER ⛔ WITHHELD 2026-12-04: not cleared for use; nothing read, nothing written. '
            'See PROME/tools/tests/ACCEPTANCE_broker_file_reader_2026-12-04.md.')


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('--dir')
    ap.add_argument('--positions')
    ap.add_argument('--activity')
    ap.add_argument('--no-activity', action='store_true')
    ap.add_argument('--out')
    ap.add_argument('--check', action='store_true', help='parse and verify; write nothing')
    a = ap.parse_args(argv)
    if os.environ.get(WITHHELD_ENV) != '1':
        print(WITHHELD, file=sys.stderr)
        return 2
    try:
        return run(a)
    except Stop as e:
        print(f'BROKER-FILE-READER ⛔ stopped: {e}', file=sys.stderr)
        return 2
    except Exception as e:      # never a traceback: it could carry a cell, and exit 1 means "did not tie"
        print(f'BROKER-FILE-READER ⛔ stopped: unexpected {type(e).__name__}; nothing written', file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
