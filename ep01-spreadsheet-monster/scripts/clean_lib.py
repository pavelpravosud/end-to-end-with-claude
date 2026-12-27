import re, datetime as dt, unicodedata
MON={m:i+1 for i,m in enumerate(['jan','feb','mar','apr','may','jun','jul','aug','sep','oct','nov','dec'])}
def money(v):
    if v in (None,'','see notes'): return None
    if isinstance(v,(int,float)): return round(float(v),2)
    s=str(v).lower().replace('eur','').replace('€','').strip()
    if re.search(r'\d\.\d{3},\d\d$',s) or re.search(r',\d\d$',s): s=s.replace('.','').replace(',','.')
    else: s=s.replace(',','')
    try: return round(float(s),2)
    except: return None
def norm_name(s):
    s=unicodedata.normalize('NFKD',str(s)).encode('ascii','ignore').decode().lower()
    s=re.sub(r'\b(s\.?\s?l\.?\s?u?|slu|ltd|autonomo)\b\.?','',s)
    return re.sub(r'\s+',' ',re.sub(r'[^a-z ]','',s)).strip()
def parse_date(v, dayfirst=True):
    """returns (date, ambiguous_flag)"""
    if isinstance(v,dt.datetime): return v.date(),False
    if isinstance(v,dt.date): return v,False
    s=str(v).strip()
    m=re.fullmatch(r'(\d{4})-(\d\d)-(\d\d)',s)
    if m: return dt.date(*map(int,m.groups())),False
    m=re.fullmatch(r'(\d{1,2}) ([A-Za-z]{3}) (\d\d)',s)
    if m: return dt.date(2000+int(m[3]),MON[m[2].lower()],int(m[1])),False
    m=re.fullmatch(r'(\d\d)\.(\d\d)\.(\d\d)',s)
    if m: return dt.date(2000+int(m[3]),int(m[2]),int(m[1])),False
    m=re.fullmatch(r'(\d\d)/(\d\d)/(\d{4})',s)
    if m:
        a,b,y=int(m[1]),int(m[2]),int(m[3])
        if a>12: return dt.date(y,b,a),False
        if b>12: return dt.date(y,a,b),False
        return (dt.date(y,b,a) if dayfirst else dt.date(y,a,b)),True
    return None,False
def hours(v):
    if isinstance(v,(int,float)): return float(v)
    s=str(v).replace(',','.').strip()
    m=re.fullmatch(r'(\d+)h(\d\d)?',s)
    if m: return int(m[1])+(int(m[2] or 0)/60)
    m=re.fullmatch(r'(\d+) min',s)
    if m: return int(m[1])/60
    return float(s)
