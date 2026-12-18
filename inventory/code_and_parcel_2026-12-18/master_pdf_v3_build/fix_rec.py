
import glob, os
os.chdir('/workspace/gro115_v3')
p='fixes.py'
s=open(p).read()
s += r'''

_prev_v3 = fixes_v3
def fixes_v3(t):
    t = _prev_v3(t)
    t = t.replace("Counsel admitted to FPPC Enforcement (Feb. 25, 2022) that Pedroza served as loan guarantor",
                  "A Feb. 25, 2022 counsel statement to FPPC Enforcement (Lead / unverified; the letter is not held on disk) reportedly said Pedroza served as loan guarantor")
    t = t.replace("Visit Napa Valley County contracts total $57,784,970.77.",
                  "Visit Napa Valley County contracts: verified total $55,847,552.77 (FY22–FY27); the $57,784,970.77 grand total is an unreconciled Lead ($1,937,418 gap).")
    t = t.replace("(plus $1,937,418 in FY16–FY21 = $57,784,970.77 total)",
                  "(plus $1,937,418 in FY16–FY21 = $57,784,970.77 grand total, an unreconciled Lead)")
    t = t.replace("| **Grand Total VNV County Contracts** |", "| **Grand Total VNV County Contracts (unreconciled Lead)** |")
    return t
'''
open(p,'w').write(s)

os.chdir('filings')
f=glob.glob('04_*.md')[0]
t=open(f).read()
a="Counsel admitted to FPPC Enforcement (Feb. 25, 2022) that Pedroza served as loan guarantor"
print('found' if a in t else 'missing')
t=t.replace(a,"A Feb. 25, 2022 counsel statement to FPPC Enforcement (Lead / unverified; the letter is not held on disk) reportedly said Pedroza served as loan guarantor")
open(f,'w').write(t)
