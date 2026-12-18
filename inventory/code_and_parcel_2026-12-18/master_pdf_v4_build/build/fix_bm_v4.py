from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject
OUT='/workspace/pedroza_canonical_code_inventory/PEDROZA_NETWORK_COMPLETE_END_TO_END_v4_2026-12-18.pdf'
r=PdfReader(OUT)
w=PdfWriter(); w.append(r)
def find(o):
    for it in o:
        if isinstance(it,list): yield from find(it)
        else: yield it
for it in find(w.outline):
    d=it.get_object()
    if '/Page' in d and isinstance(d['/Page'], int):
        idx=int(d['/Page']); d[NameObject('/Page')] = w.pages[idx].indirect_reference; print('fixed', it.title, idx+1)
with open(OUT,'wb') as fh: w.write(fh)
