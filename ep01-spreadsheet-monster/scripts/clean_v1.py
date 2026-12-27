# First pass: read every ticket date day-first (European). Then check against ticket-number order.
import sys; sys.path.insert(0,'scripts')
from openpyxl import load_workbook
from clean_lib import *
wb=load_workbook('data/Northgate_IT_ALL_FINAL_v3_USE_THIS.xlsx')
tk=[]
for r in wb['TICKETS 2024-25'].iter_rows(min_row=2,values_only=True):
    if isinstance(r[2],str) and r[2].startswith('TOTAL'): continue
    d,amb=parse_date(r[1],dayfirst=True); tk.append((r[0],d))
bad=0
for k in range(2,len(tk)-2):
    nb=sorted(x[1] for x in tk[k-2:k+3] if x is not tk[k]); med=nb[len(nb)//2]
    if abs((tk[k][1]-med).days)>20: bad+=1
print(f"parsed {len(tk)} tickets day-first")
print(f"VALIDATION: {bad} tickets sit more than 20 days away from their neighbours in the number sequence")
