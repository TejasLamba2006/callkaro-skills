"""Build the ultimate RCA workbook: Pre-read, Funnel, Disposition by stage, Issues.

usage:
  python -I build_rca_xlsx.py --config rca.json --calls out/calls_annotated.jsonl --metrics out/metrics.json \
      --issues out/issues.json --out out/RCA.xlsx [--keep-manual old/RCA.xlsx]
  python -I build_rca_xlsx.py --selftest

Inputs come from callkaro-funnel-report (pull_calls.py, funnel.py). The lead's furthest stage is read from
metrics.json lead_rows, so stage logic lives only in funnel.py. Minutes and cost are summed per lead from the
calls file: duration (seconds) / 60, and credits where 1 credit = Rs 1.

issues.json: {"coverage": {"<category>": "<one line, or 'none found'>"},
              "issues": [{"change": "T1", "who": "Function (negotiation_step)", "issue": "...",
                          "calls_at_stake": "...", "script_line": "...", "solution": "1. ...\n2. ...",
                          "samples": [{"call_id": "...", "what_happens": "..."}],
                          "do_first": true, "status": "To do"}]}
rca.json: a funnel-report config plus purpose, language, disposition_field (default disposition_reason).

--keep-manual copies Status, Verified after listening and Our solution (manual) from an earlier workbook
by Change id, so re-running after the listening pass keeps the hand-written columns.
"""
import argparse
import collections
import io
import json
import os
import sys
import tempfile

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font, PatternFill

HEADER = ['Language', 'Version', 'Version ID', 'Change', 'Who does it', 'Issue (what goes wrong)', 'Calls at stake',
          'Script line / setting today (exact words)', 'Solution / change (step by step)',
          'Sample call IDs (3 or more)', 'What happens in each sample', 'Status',
          'Verified after listening (Y/N)', 'Our solution (manual)']
MANUAL = ['Status', 'Verified after listening (Y/N)', 'Our solution (manual)']
WIDTHS = [10, 22, 26, 8, 26, 50, 30, 60, 60, 28, 60, 10, 14, 50]
YELLOW = PatternFill('solid', fgColor='FFFF00')
BOLD = Font(bold=True)
WRAP = Alignment(wrap_text=True, vertical='top')


def get(rec, path):
    for p in path.split('.'):
        rec = rec.get(p) if isinstance(rec, dict) else None
    return rec


def lead_totals(calls, disp_field):
    """Per lead: minutes, credits, last call's disposition."""
    out = {}
    for c in sorted(calls, key=lambda r: r.get('at') or ''):
        t = out.setdefault(c.get('lead') or c['id'], {'min': 0.0, 'cr': 0.0, 'disp': ''})
        t['min'] += (c.get('duration') or 0) / 60
        t['cr'] += float(c.get('credits') or 0)
        t['disp'] = (str(get(c, disp_field) or '').strip() or '(blank)')[:120]
    return out


def read_manual(path):
    ws = load_workbook(path)['Issues']
    rows = list(ws.iter_rows(values_only=True))
    hdr = list(rows[1])
    ci = hdr.index('Change')
    return {r[ci]: {k: r[hdr.index(k)] for k in MANUAL if k in hdr} for r in rows[2:] if r[ci]}


def build(cfg, calls, metrics, issues, out, keep=None):
    stages = [s['label'] for s in cfg['stages']]
    idx = {s: i for i, s in enumerate(stages)}
    tot = lead_totals(calls, cfg.get('disposition_field', 'disposition_reason'))
    leads = [{**r, **tot.get(r['lead'], {'min': 0.0, 'cr': 0.0, 'disp': '(no call)'}),
              'lvl': idx.get(r['final_stage'], -1)} for r in metrics['lead_rows']]
    wb = Workbook()

    # Pre-read
    ws = wb.active
    ws.title = 'Pre-read'
    versions = cfg.get('versions') or ['all versions']
    rows = [('Purpose', cfg.get('purpose', '')), ('Agent', cfg.get('agent_id', '')),
            ('Versions', ', '.join(versions)), ('Language', cfg.get('language', '')),
            ('Window (IST)', f"{cfg['window']['start_ist']} to {cfg['window']['end_ist']}"),
            ('Calls / leads / deals', f"{metrics['calls']} / {metrics['leads']} / {metrics['deals']}"),
            ('Human calls', metrics.get('human_calls', '')),
            ('Conversion rule', json.dumps(cfg.get('success'), ensure_ascii=False)),
            ('Cost', '1 credit = Rs 1; credits summed per lead'), ('', '')]
    rows += [(f'Stage: {s["label"]}', json.dumps(s.get('rule'), ensure_ascii=False) if s.get('rule') else 'every called lead')
             for s in cfg['stages']]
    rows += [('', '')] + [(f'Checked: {k}', v) for k, v in (issues.get('coverage') or {}).items()]
    rows += [(f'Default used', d) for d in cfg.get('defaults_used', [])]
    for r in rows:
        ws.append(list(r))
    for c in ws['A']:
        c.font = BOLD
    ws.column_dimensions['A'].width, ws.column_dimensions['B'].width = 28, 110

    # Funnel: counts and totals are values, rates and per-lead numbers are formulas
    ws = wb.create_sheet('Funnel')
    ws.append(['Stage', 'Leads', '% of previous', '% of first stage', 'Minutes (total)', 'Minutes per lead',
               'Cost Rs (total)', 'Cost per lead Rs'])
    for k, s in enumerate(stages):
        g = [x for x in leads if (x['reached'][k] if 'reached' in x else x['lvl'] >= k)]  # reached handles branched stages
        r = k + 2
        ws.append([s, len(g), f'=IF(B{r - 1}=0,"",B{r}/B{r - 1})' if k else '', f'=IF($B$2=0,"",B{r}/$B$2)',
                   round(sum(x['min'] for x in g), 2), f'=IF(B{r}=0,"",E{r}/B{r})',
                   round(sum(x['cr'] for x in g), 2), f'=IF(B{r}=0,"",G{r}/B{r})'])
    r = len(stages) + 2
    deals = [x for x in leads if x.get('agreed')]
    ws.append(['Converted (deal)', len(deals), f'=IF(B{r - 1}=0,"",B{r}/B{r - 1})', f'=IF($B$2=0,"",B{r}/$B$2)',
               round(sum(x['min'] for x in deals), 2), f'=IF(B{r}=0,"",E{r}/B{r})',
               round(sum(x['cr'] for x in deals), 2), f'=IF(B{r}=0,"",G{r}/B{r})'])
    ws.append([])
    ws.append(['Cost per conversion Rs', f'=IF(B{r}=0,"",G2/B{r})'])
    for row in ws.iter_rows(min_row=2, max_row=r):
        row[2].number_format = row[3].number_format = '0.0%'
        row[5].number_format = row[7].number_format = '0.00'
    for c, w in zip('ABCDEFGH', [26, 10, 14, 16, 16, 16, 16, 16]):
        ws.column_dimensions[c].width = w
    for c in ws[1]:
        c.font = BOLD

    # Disposition by furthest stage (lead level, last call's disposition)
    ws = wb.create_sheet('Disposition by stage')
    cols = stages + ['none']
    grid = collections.defaultdict(collections.Counter)
    for x in leads:
        grid[x['disp']][x['final_stage']] += 1
    ws.append(['Disposition (last call)'] + cols + ['Total'])
    for d, cnt in sorted(grid.items(), key=lambda kv: -sum(kv[1].values())):
        ws.append([d] + [cnt.get(c, 0) for c in cols] + [sum(cnt.values())])
    ws.column_dimensions['A'].width = 60
    for c in ws[1]:
        c.font = BOLD
    ws.freeze_panes = 'B2'

    # Issues, Retail-Tejas format + 2 manual columns
    ws = wb.create_sheet('Issues')
    lang, ver, vid = cfg.get('language', ''), ', '.join(versions), ', '.join(cfg.get('version_ids') or [])
    ws.append([f"{cfg.get('name', 'Agent')}, version {ver} ({lang}). Goal: {cfg.get('purpose', '')}. "
               "Work top to bottom: yellow rows first. Each row has the problem, the exact words or setting in the bot "
               "today, the change step by step, and 3 or more real calls that show the problem. Set Status as you go."])
    ws.append(HEADER)
    manual = read_manual(keep) if keep else {}
    for it in issues.get('issues', []):
        s = it.get('samples') or []
        m = manual.get(it['change'], {})
        ws.append([lang, ver, vid, it['change'], it.get('who', ''), it.get('issue', ''), it.get('calls_at_stake', ''),
                   it.get('script_line', ''), it.get('solution', ''), '\n'.join(x['call_id'] for x in s),
                   '\n'.join(f"{i}. {x.get('what_happens', '')}" for i, x in enumerate(s, 1)),
                   m.get('Status') or it.get('status', 'To do'),
                   m.get('Verified after listening (Y/N)') or '', m.get('Our solution (manual)') or ''])
        if it.get('do_first'):
            for c in ws[ws.max_row]:
                c.fill = YELLOW
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.alignment = WRAP
    for c in ws[2]:
        c.font = BOLD
    for i, w in enumerate(WIDTHS):
        ws.column_dimensions[chr(65 + i)].width = w
    ws.freeze_panes = 'A3'
    wb.save(out)


def selftest():
    cfg = {'name': 'Test agent', 'agent_id': 'a1', 'versions': ['v1'], 'version_ids': ['vid1'], 'language': 'Hindi',
           'purpose': 'more price agreed', 'window': {'start_ist': '2026-12-01 00:00', 'end_ist': '2026-12-02 00:00'},
           'success': {'field': 'x', 'op': 'truthy'},
           'stages': [{'key': 'called', 'label': 'Called', 'rule': None}, {'key': 'human', 'label': 'Human', 'rule': {'is_human': True}},
                      {'key': 'price', 'label': 'Price said', 'rule': None}]}
    calls = [{'id': 'c1', 'lead': 'L1', 'at': '1', 'duration': 60, 'credits': 4, 'disposition_reason': 'no answer'},
             {'id': 'c2', 'lead': 'L1', 'at': '2', 'duration': 120, 'credits': 6, 'disposition_reason': 'deal'},
             {'id': 'c3', 'lead': 'L2', 'at': '1', 'duration': 30, 'credits': 2, 'disposition_reason': 'busy'},
             {'id': 'c4', 'lead': 'L3', 'at': '1', 'duration': 0, 'credits': 1, 'disposition_reason': ''}]
    metrics = {'calls': 4, 'leads': 3, 'deals': 1, 'human_calls': 2,
               'lead_rows': [{'lead': 'L1', 'final_stage': 'Price said', 'agreed': True},
                             {'lead': 'L2', 'final_stage': 'Human', 'agreed': False},
                             {'lead': 'L3', 'final_stage': 'Called', 'agreed': False}]}
    issues = {'coverage': {'language_switch': 'none found'},
              'issues': [{'change': 'T1', 'who': 'Function (x)', 'issue': 'DO FIRST. a', 'do_first': True,
                          'samples': [{'call_id': 'c1', 'what_happens': 'p'}, {'call_id': 'c2', 'what_happens': 'q'}]},
                         {'change': 'T2', 'who': 'Config', 'issue': 'b'}]}
    d = tempfile.mkdtemp()
    a, b = os.path.join(d, 'a.xlsx'), os.path.join(d, 'b.xlsx')
    build(cfg, calls, metrics, issues, a)
    wb = load_workbook(a)
    assert wb.sheetnames == ['Pre-read', 'Funnel', 'Disposition by stage', 'Issues'], wb.sheetnames
    iss = wb['Issues']
    assert [c.value for c in iss[2]] == HEADER
    assert iss['D3'].value == 'T1' and iss['A3'].fill.fgColor.rgb.endswith('FFFF00') and iss['J3'].value == 'c1\nc2'
    f = wb['Funnel']
    assert [f[f'B{r}'].value for r in (2, 3, 4, 5)] == [3, 2, 1, 1]          # called, human, price, deal
    assert f['E2'].value == 3.5 and f['G2'].value == 13                       # 210 s = 3.5 min; 13 credits
    assert f['E3'].value == 3.5 and f['G3'].value == 12                       # L1 + L2
    disp = {r[0].value: r[-1].value for r in wb['Disposition by stage'].iter_rows(min_row=2)}
    assert disp == {'deal': 1, 'busy': 1, '(blank)': 1}, disp                # last call per lead
    iss['M3'], iss['N3'], iss['L3'] = 'Y', 'raise max by 5000', 'Done'
    wb.save(a)
    build(cfg, calls, metrics, issues, b, keep=a)
    iss = load_workbook(b)['Issues']
    assert (iss['L3'].value, iss['M3'].value, iss['N3'].value) == ('Done', 'Y', 'raise max by 5000')
    assert iss['L4'].value == 'To do' and iss['M4'].value is None
    print('selftest ok')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--selftest', action='store_true')
    ap.add_argument('--config')
    ap.add_argument('--calls')
    ap.add_argument('--metrics')
    ap.add_argument('--issues')
    ap.add_argument('--out')
    ap.add_argument('--keep-manual')
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if not all([a.config, a.calls, a.metrics, a.issues, a.out]):
        ap.error('--config --calls --metrics --issues --out are required')
    load = lambda p: json.load(io.open(p, encoding='utf-8'))
    calls = [json.loads(x) for x in io.open(a.calls, encoding='utf-8') if x.strip()]
    build(load(a.config), calls, load(a.metrics), load(a.issues), a.out, a.keep_manual)
    print('wrote', a.out)


if __name__ == '__main__':
    sys.exit(main())
