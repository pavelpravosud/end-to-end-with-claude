# Deliberately messy workbook for a fictional IT support company (sample data).
import random, datetime as dt
from openpyxl import Workbook
from openpyxl.styles import PatternFill, Font
random.seed(11)
wb=Workbook()
GREEN=PatternFill('solid',fgColor='C6EFCE'); YEL=PatternFill('solid',fgColor='FFEB9C'); RED=PatternFill('solid',fgColor='FFC7CE'); BLUE=PatternFill('solid',fgColor='DDEBF7')
B=Font(bold=True)
first=['Garcia','Lopez','Martin','Sanchez','Perez','Gomez','Ruiz','Diaz','Moreno','Alvarez','Romero','Navarro','Torres','Dominguez','Vazquez','Ramos','Gil','Serrano','Blanco','Molina','Castro','Ortiz','Rubio','Marin','Sanz','Iglesias','Nunez','Medina','Garrido','Cortes']
biz=['Cafe','Studio','Design','Logistics','Dental','Bakery','Architects','Consulting','Motors','Fitness','Print','Legal','Clinic','Imports','Media','Solar','Events','Optica','Foods','Labs']
forms=['SL','S.L.','sl','SLU','Ltd','']
clients=[]
for i in range(150):
    n=f"{random.choice(first)} {random.choice(biz)}"
    while n in [c[0] for c in clients]: n=f"{random.choice(first)} {random.choice(first)} {random.choice(biz)}"
    clients.append((n, random.choice(['Basic','Pro','Pro','Premium']), random.choice([99,149,199,249,299,399,499])))
def typo(name):
    t=random.choice(['upper','acc','dot','space','drop'])
    if t=='upper': return name.upper()
    if t=='acc': return name.replace('a','á',1).replace('e','é',1)
    if t=='dot': return name+' S.L.'
    if t=='space': return name.replace(' ','  ')
    return name[:-1]
def money(v):
    s=random.random()
    if s<.35: return round(v,2)
    if s<.55: return f"€{v:,.2f}".replace(',','X').replace('.',',').replace('X','.')
    if s<.7: return f"{v:.0f} eur"
    if s<.82: return f"{v:.2f}"
    if s<.9: return f"{v:,.2f}€"
    return f"{v:.2f} EUR"
def messydate(d):
    s=random.random()
    if s<.35: return d
    if s<.55: return d.strftime('%d/%m/%Y')
    if s<.68: return d.strftime('%Y-%m-%d')
    if s<.8: return d.strftime('%-d %b %y')
    if s<.9: return d.strftime('%m/%d/%Y')   # the trap: US format mixed in
    return d.strftime('%d.%m.%y')
# ---- CLIENTS
ws=wb.active; ws.title='CLIENTS'
ws.merge_cells('A1:G1'); ws['A1']='CLIENT LIST  (updated?? ask Ana)'; ws['A1'].font=Font(bold=True,size=14)
ws.append(['Client','Office contact','Email','Phone','Plan','Monthly fee','Notes']); [setattr(c,'font',B) for c in ws[2]]
rows=[]
for n,plan,fee in clients:
    contact=random.choice(['Office manager','Reception','Owner','IT contact','Practice manager'])
    email=random.choice([f"it@{n.split()[0].lower()}{n.split()[-1].lower()}.es",'',f"info@{n.split()[-1].lower()}{random.randint(1,99)}.com"])
    ph=random.choice([f"9{random.randint(10,99)} {random.randint(100,999)} {random.randint(100,999)}", f"+34 9{random.randint(10000000,99999999)}",''])
    rows.append([random.choice([n,n,n,n+' '+random.choice(forms)]).strip(),contact,email,ph,random.choice([plan,plan.lower(),plan.upper()]),money(fee) if random.random()>.06 else 'see notes',random.choice(['','','','remote only','alarm code at desk','NEW 2025','moved to Pro','x'])])
for i in random.sample(range(len(clients)),26):
    r=list(rows[i]); r[0]=typo(clients[i][0]); r[2]=r[2] or 'no email'; rows.append(r)
random.shuffle(rows)
for r in rows: ws.append(r)
for i in random.sample(range(3,ws.max_row),6): ws.row_dimensions[i].hidden=True
# ---- DEVICES
wv=wb.create_sheet('DEVICES')
wv.append(['Serial','Client','Model','Used by','Bought','Warranty until','Cost','Comment']); [setattr(c,'font',B) for c in wv[1]]
models=['Dell Latitude 5440','Lenovo ThinkPad T14','HP EliteBook 840','MacBook Air M2','Dell OptiPlex 7010','Surface Laptop 5','HP ProDesk 400','iMac 24']
roles=['Reception','Owner','Designer 1','Designer 2','Front desk','Accounts PC','Meeting room','Laptop 3','Spare','Warehouse','Dr. office','Admin']
for k in range(620):
    n,_,_=random.choice(clients); m=random.choice(models)
    b=dt.date(2019,1,1)+dt.timedelta(days=random.randint(0,2400)); w=b+dt.timedelta(days=365*random.choice([1,2,3]))
    st=random.random(); fill,cmt=(GREEN,'') if st<.7 else (YEL,'in repair?') if st<.82 else (RED,random.choice(['lost','stolen?','retired',''])) if st<.9 else (None,random.choice(['','','ask client','old one']))
    wv.append([f"{m.split()[0][:2].upper()}{random.randint(100000,999999)}",n if random.random()>.2 else typo(n),m,random.choice(roles),messydate(b),messydate(w) if random.random()>.08 else 'n/a',money(random.choice([649,799,899,1099,1299,1499,1799])),cmt])
    if fill:
        for c in wv[wv.max_row]: c.fill=fill
# ---- LICENCES (renewal status = colour)
wl=wb.create_sheet('LICENCES')
wl.append(['Product','Client','Seats','Cost / month','Renews','Status','Comment']); [setattr(c,'font',B) for c in wl[1]]
prods=[('Microsoft 365 Business',11.7),('Adobe Creative Cloud',62),('Antivirus Pro',4.5),('Backup 1TB',9),('Google Workspace',13.6),('Zoom Pro',13),('Accounting cloud',35)]
for k in range(430):
    n,_,_=random.choice(clients); p,u=random.choice(prods); seats=random.choice([1,2,3,4,5,6,8,10,12])
    st=random.random(); fill=GREEN if st<.66 else YEL if st<.8 else RED if st<.9 else None
    if fill is RED: ren=dt.date(2025,1,1)+dt.timedelta(days=random.randint(0,350))
    elif fill is YEL: ren=dt.date(2025,12,30)+dt.timedelta(days=random.randint(0,45))
    else: ren=dt.date(2025,1,1)+dt.timedelta(days=random.randint(0,420))
    wl.append([p if random.random()>.2 else p.lower(),n if random.random()>.18 else typo(n),seats if random.random()>.1 else f"{seats} seats",money(u*seats),messydate(ren),random.choice(['','','','auto','manual','PAID?','']),random.choice(['','','client card','check invoice','renews monthly',''])])
    if fill:
        for c in wl[wl.max_row]: c.fill=fill
# ---- TICKETS (ticket numbers rise with time)
wt=wb.create_sheet('TICKETS 2024-25')
wt.append(['Ticket','Date','Client','Tech','Issue','Time','Billable?']); [setattr(c,'font',B) for c in wt[1]]
techs={'Maria Ruiz':['MR','M.R.','Maria','maria'],'Ana Torres':['AT','Ana','A.T.'],'Javier Gil':['JG','Javi','J.Gil'],'Lucia Marin':['LM','Lucia','L.M.']}
tk=4000; cur=None
for k in range(860):
    d=dt.date(2024,1,2)+dt.timedelta(days=int(k*0.84)+random.randint(0,1))
    if cur and d.month!=cur.month:
        wt.append([None,None,f'TOTAL {cur.strftime("%B").upper()}',None,None,'=SUM(...)','??'])
        for c in wt[wt.max_row]: c.fill=BLUE; c.font=B
    cur=d; tk+=1; num=tk if random.random()>.012 else tk-1
    who=random.choice(list(techs)); n,_,_=random.choice(clients); h=random.choice([0.25,0.5,1,1.5,2,3])
    tm=random.choice([h, f"{int(h)}h{int((h%1)*60):02d}" if h%1 else f"{int(h)}h", f"{int(h*60)} min", str(h).replace('.',',')])
    wt.append([num,messydate(d),n if random.random()>.22 else typo(n),random.choice(techs[who]),random.choice(['printer offline','password reset','new laptop setup','email not syncing','VPN down','backup failed','wifi slow','virus alert','Outlook crash','screen broken']),tm,random.choice(['Y','yes','N','x','','no','Y'])])
wc=wb.create_sheet('Copy of DEVICES (2)')
for r in list(wv.iter_rows(values_only=True))[:300]: wc.append(r)
wn=wb.create_sheet('Sheet7')
for t in ['admin passwords moved to the blue notebook','renewals - Maria to check July','ask Javi re: duplicate ticket 4412??','DO NOT DELETE','=VLOOKUP(B2,CLIENTS!A:F,6,0)']: wn.append([t])
for s in wb.worksheets:
    for col in 'ABCDEFGH': s.column_dimensions[col].width=18
import os; os.makedirs('data',exist_ok=True); wb.save('data/Northgate_IT_ALL_FINAL_v3_USE_THIS.xlsx')
print({s.title:s.max_row for s in wb.worksheets}, sum(s.max_row for s in wb.worksheets))
