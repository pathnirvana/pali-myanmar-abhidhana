"""Check the page texts against the page lists. Changes nothing. Needs only Python 3.
usage: python3 tools/check_text.py [BOOK ...]        checks text/ (default: all books)
       python3 tools/check_text.py --dir work/out 07 checks a new reading of book 07 in work/out/07/
Reports: files missing or extra, wrong strip markers, line counts far from the image, a reader stuck in a loop,
many unreadable signs, many non-Myanmar characters. Pages in KNOWN were compared with the scan and are right."""
import sys,os,re,csv,collections
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
KNOWN={'4a':{861},'4c':{4},'10':{981},'11':{504},'13':{895},'15':{853},'18':{3,240,494,888},'19':{2}}   # stamps, stained or badly printed pages, a table with empty rows
def pages(b): return {int(r['scan_page']):r for r in csv.DictReader(open(R+f'pages/{b}.csv',encoding='utf8'))}
def test(t,r):
    kind=r['layout']; n={k:int(v) for k,v in (x.split('=') for x in r['lines'].split())}; bad=[]; al=[]
    parts=re.split(r'^#([LRF][123])[ \t]*$',t,flags=re.M)
    if parts[1::2]!=sorted(n): return ['strip markers '+' '.join(parts[1::2])]
    if parts[0].strip(): bad.append('text before the first marker')
    for s,x in zip(parts[1::2],parts[2::2]):
        L=[l.strip() for l in x.split('\n') if l.strip()]; al+=L
        if kind=='banner' and s=='F1': continue
        if abs(len(L)-n[s])>max(2,round(.12*n[s])): bad.append(f'{s}: {len(L)} lines, image has {n[s]}')
        if kind=='columns' and any(len(a)>130 for a in L): bad.append(f'{s}: very long line')
    c=collections.Counter(l for l in al if len(l)>12)
    for l in list(c):   # short cross-references ("see X") are really printed under many entries
        if l.endswith('ကြည့်။') and len(l)<40 and c[l]<12: del c[l]
    if any(len(''.join(al[i:i+k]))>12 and al[i:i+k]==al[i+k:i+2*k]==al[i+2*k:i+3*k] for k in range(1,6) for i in range(len(al)-3*k+1)): bad.append('the same lines three times running')
    if c and c.most_common(1)[0][1]>=9: bad.append(f'one line {c.most_common(1)[0][1]} times')
    body=re.sub(r'\s','',''.join(al)); box=body.count('▢')
    if box>8: bad.append(f'{box} unreadable signs')
    ok=sum('\u1000'<=ch<='\u109f' or ch in '[]()+=-–—.,“”‘’\'"?!…⟨⟩▢*:;/|{}' for ch in body); lat=r['latin']=='yes'
    if body and len(body)-ok>max(15,(.7 if lat and kind=='full' else .25 if kind=='full' or lat else .03)*len(body)): bad.append(f'{len(body)-ok} non-Myanmar characters')
    return bad
if __name__=='__main__':
    a=sys.argv[1:]; D=R+'text'
    if a[:1]==['--dir']: D=a[1]; a=a[2:]
    total=faults=0
    for b in a or [r['book'] for r in csv.DictReader(open(R+'sources.csv'))]:
        P=pages(b); want={p for p,r in P.items() if r['layout']!='blank'}; have={int(f[:-4]) for f in os.listdir(f'{D}/{b}') if re.fullmatch(r'\d{4}\.txt',f)}
        out=[(p,['file missing']) for p in sorted(want-have)]+[(p,['file for a blank or unknown page']) for p in sorted(have-want)]; known=0
        for p in sorted(want&have):
            bad=test(open(f'{D}/{b}/{p:04d}.txt',encoding='utf8').read(),P[p])
            if bad and p in KNOWN.get(b,{}) and D==R+'text': known+=1
            elif bad: out.append((p,bad))
        for p,x in out: print(f'{b}/{p:04d}',*x,sep='; ')
        print(f'{b}: {len(have)} files, {len(out)} to look at'+(f', {known} known exceptions' if known else '')); total+=len(have); faults+=len(out)
    print(total,'files,',faults,'to look at'); sys.exit(1 if faults else 0)
