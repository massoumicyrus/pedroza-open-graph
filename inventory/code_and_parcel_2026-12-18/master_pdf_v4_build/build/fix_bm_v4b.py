from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject, NumberObject
OUT='/workspace/pedroza_canonical_code_inventory/PEDROZA_NETWORK_COMPLETE_END_TO_END_v4_2026-12-18.pdf'
r=PdfReader(OUT)
w=PdfWriter(); w.append(r)
root=w._root_object['/Outlines'].get_object()
def kids(node):
    out=[]; k=node.get('/First')
    while k is not None:
        k=k.get_object(); out.append(k); k=k.get('/Next')
    return out
tops=kids(root)
part5=[t for t in tops if str(t.get('/Title','')).startswith('Part 5 — Appendix filings')]
for p in part5:
    # destination = first child page if any, else page 113
    ch=kids(p)
    dest = ch[0].get('/Dest') if ch and ch[0].get('/Dest') is not None else None
    if dest is not None:
        p[NameObject('/Dest')]=dest
    if '/A' in p: del p['/A']
    print('fixed parent', p.get('/Title'))
# remove duplicate top-level Part 6 entries
seen=set(); prev=None; removed=0
for t in tops:
    title=str(t.get('/Title',''))
    if title.startswith('Part 6'):
        if title in seen:
            nxt=t.get('/Next'); prv=t.get('/Prev')
            if prv is not None:
                if nxt is not None: prv.get_object()[NameObject('/Next')]=nxt
                else: del prv.get_object()['/Next']
            if nxt is not None: nxt.get_object()[NameObject('/Prev')]=prv
            if root.get('/Last') and root['/Last'].get_object() is t and prv is not None:
                root[NameObject('/Last')]=prv
            root[NameObject('/Count')]=NumberObject(int(root.get('/Count',0))-1)
            removed+=1
            continue
        seen.add(title)
print('removed dup', removed)
with open(OUT,'wb') as fh: w.write(fh)
