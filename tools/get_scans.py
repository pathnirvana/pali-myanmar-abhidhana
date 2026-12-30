"""Fetch the scans named in sources.csv into scans/ and check size and SHA-256. Needs only Python 3.
usage: python3 tools/get_scans.py BOOK [BOOK ...]   or   python3 tools/get_scans.py all   (about 1 GB)"""
import sys,os,csv,hashlib,urllib.request
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
S={r['book']:r for r in csv.DictReader(open(R+'sources.csv'))}; a=sys.argv[1:]
if not a: sys.exit(__doc__)
os.makedirs(R+'scans',exist_ok=True); bad=0
for b in S if a==['all'] else a:
    r=S[b]; f=R+'scans/'+r['file']
    if not os.path.exists(f): urllib.request.urlretrieve(r['url'],f+'.part'); os.rename(f+'.part',f)
    h=hashlib.sha256()
    with open(f,'rb') as x:
        while d:=x.read(1<<20): h.update(d)
    ok=h.hexdigest()==r['sha256'] and os.path.getsize(f)==int(r['bytes']); bad+=not ok; print(r['file'],'ok' if ok else 'DIFFERENT from sources.csv')
sys.exit(bool(bad))
