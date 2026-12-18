
import re, sys
from pypdf import PdfReader
OUT = sys.argv[1] if len(sys.argv) > 1 else '/workspace/pedroza_canonical_code_inventory/PEDROZA_NETWORK_COMPLETE_END_TO_END_v3_2026-12-18.pdf'
r = PdfReader(OUT)
pages = [p.extract_text() or '' for p in r.pages]
flat = [re.sub(r'\s+', ' ', t) for t in pages]
allflat = ' '.join(flat)
# appendix start
app_start = None
for i, t in enumerate(flat):
    if 'Reply to Teresa Bledsoe' in t and i > 50:
        app_start = i; break
print('pages', len(pages), 'appendix starts page', app_start + 1 if app_start is not None else None)
bad = ['1334301', 'Vinedos Distribution', '670515', '91000(c)', '0.590', 'Dec. 4, 2018', 'no plan at all', 'Ranch 155', 'CSPA v. Northern', 'E.D. Cal', '302-' + '4175', '302.' + '4175', 'Tro' + 'on', 'Silver' + 'ado Springs']
for b in bad:
    n = allflat.lower().count(b.lower())
    print(f'{b!r}: {n}')
for b in ['3149 ' + 'Vichy', '032-550-014', '2344 Old Sonoma', '1695.7', '84308', 'Hernandez', '1861047', 'Guardrail', 'guardrail']:
    hits = [i+1 for i, t in enumerate(flat) if b.lower() in t.lower()]
    print(f'{b!r}: pages {hits}')
# 049-010-037 unassessed vines
for i, t in enumerate(flat):
    for m in re.finditer(r'unassessed', t, flags=re.I):
        ctx = t[max(0, m.start()-220): m.end()+160]
        if '049-010-037' in ctx or 'Monticello' in ctx or 'La Amistad' in ctx:
            print('UNASSESSED-CTX p', i+1, ':', ctx)
# appendix family addresses
if app_start is not None:
    appflat = ' '.join(flat[app_start:])
    for b in ['Vichy Ave', 'Vichy Avenue', 'Tro' + 'on', 'Silver' + 'ado Springs', 'residence']:
        print('appendix', b, appflat.count(b))
# bookmarks
nb = 0; badbm = []
def walk(o, d=0):
    global nb
    for x in o:
        if isinstance(x, list): walk(x, d+1); continue
        nb += 1
        try:
            pn = r.get_destination_page_number(x)
            if pn is None or pn < 0 or pn >= len(pages): badbm.append(x.title)
        except Exception as e:
            badbm.append((x.title, str(e)))
        if d < 2: print('  '*d + f'{x.title} -> {pn+1 if pn is not None else None}')
walk(r.outline)
print('bookmarks', nb, 'bad', badbm)
