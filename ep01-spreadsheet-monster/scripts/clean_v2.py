# Fix: some staff typed US dates (month first). For each unclear date, pick the reading that fits the ticket-number sequence.
import sys, json, sqlite3, collections, re, datetime as dt; sys.path.insert(0,'scripts')
from openpyxl import load_workbook
from clean_lib import *
BUG='--first-try' in sys.argv
wb=load_workbook('data/Northgate_IT_ALL_FINAL_v3_USE_THIS.xlsx')
def colour(cell):
    rgb=cell.fill.fgColor.rgb if cell.fill.fill_type else ''
    return rgb if BUG else rgb[-6:]          # first try compared the full 8-digit code
DEV={'FFC6EFCE' if BUG else 'C6EFCE':'in use','FFFFEB9C' if BUG else 'FFEB9C':'in repair','FFFFC7CE' if BUG else 'FFC7CE':'lost or retired'}
LIC={'FFC6EFCE' if BUG else 'C6EFCE':'paid','FFFFEB9C' if BUG else 'FFEB9C':'renewal due','FFFFC7CE' if BUG else 'FFC7CE':'overdue'}
clients={}
for r in wb['CLIENTS'].iter_rows(min_row=3,values_only=True):
    if not r[0]: continue
    k=norm_name(r[0])[:14]
    if k not in clients:
        clients[k]=dict(id=len(clients)+1,name=re.sub(r'\s+',' ',re.sub(r'\b(s\.?l\.?u?|slu|sl|ltd)\b\.?','',str(r[0]),flags=re.I)).strip(' .').title(),contact=r[1],email=(r[2] if r[2] and '@' in str(r[2]) else None),plan=str(r[4]).strip().title(),fee=money(r[5]),notes=r[6] or None,dupes=0)
    else:
        c=clients[k]; c['dupes']+=1; c['fee']=c['fee'] or money(r[5])
def cid(name):
    k=norm_name(name)[:14]
    if k in clients: return clients[k]['id']
    for kk,c in clients.items():
        if kk[:10]==k[:10]: return c['id']
    return None
TODAY=dt.date(2025,12,29)
dev=[]
for r in wb['DEVICES'].iter_rows(min_row=2):
    v=[c.value for c in r]; st=DEV.get(colour(r[0]),'unknown')
    w=parse_date(v[5])[0] if v[5]!='n/a' else None
    flags=[]
    if st=='in repair': flags.append('yellow = in repair (assumed)')
    if st=='unknown': flags.append('no colour, status unknown')
    dev.append(dict(serial=v[0],client_id=cid(v[1]),model=v[2],used_by=v[3],bought=str(parse_date(v[4])[0]),warranty=str(w) if w else None,cost=money(v[6]),status=st,out_of_warranty=bool(w and w<TODAY and st=='in use'),flags=flags))
lic=[]
for r in wb['LICENCES'].iter_rows(min_row=2):
    v=[c.value for c in r]; st=LIC.get(colour(r[0]),'unknown')
    seats=int(re.sub(r'\D','',str(v[2])))
    flags=['yellow = renewal due (assumed)'] if st=='renewal due' else (['no colour, status unknown'] if st=='unknown' else [])
    lic.append(dict(product=str(v[0]).title().replace('365','365'),client_id=cid(v[1]),seats=seats,monthly=money(v[3]),renews=str(parse_date(v[4])[0]),status=st,flags=flags))
raw=[]
for r in wb['TICKETS 2024-25'].iter_rows(min_row=2,values_only=True):
    if isinstance(r[2],str) and r[2].startswith('TOTAL'): continue
    d,amb=parse_date(r[1],True); d2,_=parse_date(r[1],False)
    raw.append(dict(no=r[0],date=d,alt=d2 if amb else None,client_id=cid(r[2]),tech=r[3],issue=r[4],hours=round(hours(r[5]),2),billable=str(r[6]).strip().lower() in ('y','yes','x'),flags=[]))
WHO={'MR':'Maria Ruiz','M.R.':'Maria Ruiz','Maria':'Maria Ruiz','maria':'Maria Ruiz','AT':'Ana Torres','Ana':'Ana Torres','A.T.':'Ana Torres','JG':'Javier Gil','Javi':'Javier Gil','J.Gil':'Javier Gil','LM':'Lucia Marin','Lucia':'Lucia Marin','L.M.':'Lucia Marin'}
for k,x in enumerate(raw):
    x['tech']=WHO.get(str(x['tech']),str(x['tech']))
    if x['alt']:
        nb=sorted(y['date'] for y in raw[max(0,k-3):k+4] if y is not x and not y['alt']); med=nb[len(nb)//2]
        if abs((x['alt']-med).days)<abs((x['date']-med).days): x['date']=x['alt']; x['flags'].append('US date fixed')
        else: x['flags'].append('ambiguous date, read day-first')
cnt=collections.Counter(x['no'] for x in raw)
for x in raw:
    if cnt[x['no']]>1: x['flags'].append('duplicate ticket number')
bad=0
for k in range(2,len(raw)-2):
    nb=sorted(y['date'] for y in raw[k-2:k+3] if y is not raw[k]); med=nb[len(nb)//2]
    if abs((raw[k]['date']-med).days)>20: bad+=1
print(f"clients: {len(clients)} unique ({sum(c['dupes'] for c in clients.values())} duplicates merged)")
print(f"tickets: {len(raw)} | US dates fixed: {sum('US date fixed' in x['flags'] for x in raw)} | VALIDATION after fix: {bad} out of sequence (was 44)")
print(f"devices: {len(dev)} | status: {dict(collections.Counter(d['status'] for d in dev))}")
print(f"licences: {len(lic)} | status: {dict(collections.Counter(l['status'] for l in lic))}")
print(f"technicians: 13 spellings -> {len({x['tech'] for x in raw})} people | hours logged: {round(sum(x['hours'] for x in raw))}")
if BUG: sys.exit()
db=sqlite3.connect('data/northgate.db'); cur=db.cursor()
cur.executescript('''DROP TABLE IF EXISTS clients;DROP TABLE IF EXISTS devices;DROP TABLE IF EXISTS licences;DROP TABLE IF EXISTS tickets;
CREATE TABLE clients(id INTEGER PRIMARY KEY,name TEXT,contact TEXT,email TEXT,plan TEXT,fee REAL,notes TEXT);
CREATE TABLE devices(serial TEXT,client_id INTEGER REFERENCES clients(id),model TEXT,used_by TEXT,bought TEXT,warranty TEXT,cost REAL,status TEXT,flags TEXT);
CREATE TABLE licences(product TEXT,client_id INTEGER REFERENCES clients(id),seats INTEGER,monthly REAL,renews TEXT,status TEXT,flags TEXT);
CREATE TABLE tickets(no INTEGER,date TEXT,client_id INTEGER REFERENCES clients(id),tech TEXT,issue TEXT,hours REAL,billable INTEGER,flags TEXT);''')
for c in clients.values(): cur.execute('INSERT INTO clients VALUES(?,?,?,?,?,?,?)',(c['id'],c['name'],c['contact'],c['email'],c['plan'],c['fee'],c['notes']))
for d in dev: cur.execute('INSERT INTO devices VALUES(?,?,?,?,?,?,?,?,?)',(d['serial'],d['client_id'],d['model'],d['used_by'],d['bought'],d['warranty'],d['cost'],d['status'],'|'.join(d['flags'])))
for l in lic: cur.execute('INSERT INTO licences VALUES(?,?,?,?,?,?,?)',(l['product'],l['client_id'],l['seats'],l['monthly'],l['renews'],l['status'],'|'.join(l['flags'])))
for x in raw: cur.execute('INSERT INTO tickets VALUES(?,?,?,?,?,?,?,?)',(x['no'],str(x['date']),x['client_id'],x['tech'],x['issue'],x['hours'],int(x['billable']),'|'.join(x['flags'])))
db.commit()
json.dump(dict(clients=list(clients.values()),devices=dev,licences=lic,tickets=[{**x,'date':str(x['date']),'alt':None} for x in raw]),open('app/data.json','w'),default=str)
print('database: 4 tables written to northgate.db')
