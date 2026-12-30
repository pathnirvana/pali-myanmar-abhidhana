"""Myanmar script -> roman letters for the marked pieces {pi:} {sa:} {xref:} {cite:} and for whole parts.
roman(text) -> text or None if a word cannot be Pāḷi or Sanskrit.   cite(text) -> 'Vi-a 3.396.' or None if the book sign is unknown"""
import re,csv,os,sys
# letters: consonants, vowel signs, vowels standing alone, consonants written below
CON={'က': 'k', 'ခ': 'kh', 'ဂ': 'g', 'ဃ': 'gh', 'င': 'ṅ', 'စ': 'c', 'ဆ': 'ch', 'ဇ': 'j', 'ဈ': 'jh', 'ဋ': 'ṭ', 'ဌ': 'ṭh', 'ဍ': 'ḍ', 'ဎ': 'ḍh', 'ဏ': 'ṇ', 'တ': 't', 'ထ': 'th', 'ဒ': 'd', 'ဓ': 'dh', 'န': 'n', 'ပ': 'p', 'ဖ': 'ph', 'ဗ': 'b', 'ဘ': 'bh', 'မ': 'm', 'ယ': 'y', 'ရ': 'r', 'လ': 'l', 'ဝ': 'v', 'သ': 's', 'ဟ': 'h', 'ဠ': 'ḷ', 'ဉ': 'ñ'}
VOW={'ါ': 'ā', 'ာ': 'ā', 'ိ': 'i', 'ီ': 'ī', 'ု': 'u', 'ူ': 'ū', 'ေ': 'e'}
IND={'ဣ': 'i', 'ဤ': 'ī', 'ဥ': 'u', 'ဦ': 'ū', 'ဧ': 'e', 'ဩ': 'o'}
MED={'ျ': 'y', 'ြ': 'r', 'ွ': 'v', 'ှ': 'h'}
DIG=str.maketrans('၀၁၂၃၄၅၆၇၈၉','0123456789')
CONS=dict(CON,**{'ၐ':'ś','ၑ':'ṣ','ဿ':'ss','ည':'ññ'}); INDV=dict(IND,**{'ၒ':'ṛ','ၓ':'ṝ','ဪ':'au'}); VS=dict(VOW,**{'ၖ':'ṛ','ၗ':'ṝ'})
def word(s,sa=False):
    s=s.replace('ဥာ','ဉာ').replace('ဥ်','ဉ်').replace('ဥု','ဥ'); o='';i=0;n=len(s)
    def tail():
        nonlocal i,o
        while i<n and s[i] in 'ံး': o+={'ံ':'ṃ','း':'ḥ'}[s[i]]; i+=1
    while i<n:
        c=s[i]
        if s.startswith('င်္',i): o+='ṅ'; i+=3; continue
        if s.startswith('ရ်္',i): o+='r'; i+=3; continue      # Sanskrit r before a consonant
        if c=='အ' or c in INDV:
            i+=1
            if c=='အ':
                if s[i:i+2] in('ေါ','ော'): o+='o'; i+=2
                elif i<n and s[i]=='ေ': o+='e'; i+=1
                elif i<n and s[i] in VS: o+=VS[s[i]]; i+=1
                else: o+='a'
            else: o+=INDV[c]
            tail(); continue
        if c not in CONS: return None
        o+=CONS[c] if not(c=='ည' and i+1<n and s[i+1]=='်') else 'ñ'; i+=1
        while i<n and (s[i]=='္' or s[i] in MED):
            if s[i]=='္':
                if i+1>=n or s[i+1] not in CONS: return None
                o+=CONS[s[i+1]]; i+=2
            else: o+=MED[s[i]]; i+=1
        if i<n and s[i]=='်': i+=1; continue                    # no vowel: စ် = c
        if i<n and s[i]=='ေ':
            i+=1; au=i<n and s[i]=='ဵ'; i+=au
            if i<n and s[i] in 'ါာ': o+='au' if au else 'o'; i+=1
            else: o+='ai' if au else 'e'
        elif i<n and s[i] in VS: o+=VS[s[i]]; i+=1
        elif sa and i<n and s[i]=='ဲ': o+='ai'; i+=1      # only Sanskrit; in Burmese words this sign is common
        else: o+='a'
        tail()
    return o
SGN={'၊':',','။':'.','၌':None}
def roman(t,sa=False):
    out=''
    for m in re.finditer(r'။ပ။|[က-ဿၐ-ၙ]+|[၀-၉]+|[၊။]|[\u1000-\u109f\uaa60-\uaa7f]+|.',t,re.S):
        x=m[0]
        if x=='။ပ။': out+=' … pe … '; continue
        if x in SGN: 
            if SGN[x] is None: return None
            out=out.rstrip()+SGN[x]; continue
        if re.match('[၀-၉]',x): out+=x.translate(DIG); continue
        if re.match('[\u1000-\u109f\uaa60-\uaa7f]',x):
            w=word(x,sa)
            if w is None: return None
            x=w
        elif x not in ' ”’),.' and out and out[-1] in ',.' : out+=' '
        if re.match(r'[^\W\d_]',x) and out and out[-1] in ',.' and not out.endswith('..'): out+=' '
        out+=x
    return re.sub('  +',' ',out).strip()
# ---- citations. The usual roman signs; a sign not listed is written out letter by letter
ONE={'ဝိ':'Vi','ဒီ':'Dī','မ':'Ma','သံ':'Saṃ','အံ':'Aṃ','အဘိ':'Abhi','ဇာ':'Jā','အပ':'Apa','ဋ္ဌ':'-a','ဋီ':'-ṭ','သစ်':'new','ဟောင်း':'old','သျ':'nissaya','နိသျ':'nissaya','ဓာန်':'Abhidhān','ယော':'yojanā','ကစ္စည်း':'Kaccāyana','မောဂ်':'Moggallāna','ဇာတ်':'Jātaka','ဇာတ်ဝတ္ထု':'Jātaka story','ဣတိဝုတ်':'Itivut','၎င်း':'the same','၎င်းဋီ':'the same, ṭīkā','ကျော်အောင်':'Kyaw-aung','တောင်ပေါက်':'Taungpauk','ပြာ':'Prākrit','ဝီလျံ':'William','ပါစိတ်':'Pāci','ဘာသာ':'bhāsā','ဂဏ္ဌိသစ်':'gaṇṭhi new','ဋီကာ':'ṭīkā','ပေ':'palm-leaf','ထောမ':'Thoma','ပိ':'pi','ဒု':'part 2'}
ABB=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','docs','abbreviations.csv'); MEAN={}
for r in csv.DictReader(open(ABB,encoding='utf-8')):
    MEAN.setdefault(r['sign'],{})[r['volume'].translate(DIG)]=r['meaning']
def sign(ab):
    p=[x for x in ab.split('၊') if x]; o=''
    for k,x in enumerate(p):
        y=ONE.get(x)
        if y is None: y=word(x); y=y and y[0].upper()+y[1:] if k==0 else y
        if y is None: return None
        o+=y if not o or y in('-a','-ṭ') else ' '+y
    return o
SIGNS=sorted(set(MEAN)|{'ဇာတ်၊ဋီ၊သစ်','ဇာတ်၊ဋီ၊ဟောင်း','ဇာတ်၊ဋီ','ဇာတ်၊ဋီကာ','သျ','ဝိ၊ရူ၊သျ'},key=len,reverse=True)
CITE=re.compile(r'^\s*(?P<s>'+'|'.join(re.escape(x).replace('၊',r'\s*[၊။]\s*') for x in SIGNS)+r')(?P<r>(?:\s*[၊။]?\s*(?:[၀-၉]+[\s၊။,–-]*)+)?[\s၊။]*)$')
EDITION={'သီ':'Sri Lankan','သျာ':'Thai','ကံ':'Cambodian','ဣ':'English (PTS)','က':'some'}      # signs of printed editions, before "variant reading"
BIT=sorted({y for x in SIGNS for y in x.split('၊')}|set(ONE)|{'အမရ','ပြည်','ဘုရားကြီးနိယံ','အနုဋီ','ဓ','ပ'},key=len,reverse=True)
ONE.update({'အမရ':'Amara','ပြည်':'Pyay','ဘုရားကြီးနိယံ':'Bhurākrī Nissaya','အနုဋီ':'Anuṭīkā'})
def bits(t):
    """anything else made only of known signs, numbers and marks: read from left to right. None if a letter is left"""
    o='';i=0;t=t.replace('−','–')
    while i<len(t):
        if t.startswith('နှာ',i): o=o.rstrip()+' p. '; i+=3; continue
        if t[i] in '၀၁၂၃၄၅၆၇၈၉':
            if o and re.search(r'[^\W\d_]$',o): o+=' '
            o+=t[i].translate(DIG); i+=1; continue
        if t[i] in ' –-,.?()▢': o+=t[i]; i+=1; continue
        if t[i] in '၊။': o=o.rstrip('.')+('.' if t[i]=='။' or re.search(r'\d$',o) else ' '); i+=1; continue
        b=next((x for x in BIT if t.startswith(x,i) and not(i+len(x)<len(t) and re.match('[\u102b-\u103e]',t[i+len(x)]))),None)
        if b is None: return None
        y=ONE.get(b) or word(b)
        if y is None: return None
        if not o.strip() and y[0] not in '-': y=y[0].upper()+y[1:]
        o=(o.rstrip()+y) if y in('-a','-ṭ') else o+(' ' if o and o[-1] not in ' (–-' else '')+y; i+=len(b)
    return re.sub('  +',' ',o).strip() or None
def cite(t):
    return cite1(t) or bits(t)
def cite1(t):
    q=[x for x in re.split(r'[\s၊။,]+',t) if x]
    if q and all(x in EDITION for x in q) and (len(q)>1 or q[0] in('သျာ','ကံ','ဣ','က','သီ')): return ', '.join(EDITION[x] for x in q)
    if re.fullmatch(r'[\s၊။–-]*[၀-၉][၀-၉၊။,\s–-]*',t): return re.sub(r'(?<=\d),(?=\d)',', ',t.translate(DIG).replace('။','.').strip('၊ ').replace('၊',','))      # page only
    m=CITE.match(t)
    if not m: return None
    s=sign(re.sub(r'\s*[၊။]\s*','၊',m['s']).replace(' ',''))
    if not s: return None
    r=re.sub(r'\s','',m['r']).translate(DIG); end='.' if r.endswith('။') else ''; r=r.strip('၊။')
    r=re.sub(r'^(\d)[။၊](?=\d)',r'\1.',r).replace('။','.').replace('၊',', ')
    return s+(' '+r if r else '')+end
def cite_part(p):
    """a whole part of type cite, from its own fields"""
    if p.get('abbr') and not p.get('short') and (all(x in EDITION for x in p['abbr'].split('၊')) or sign(p['abbr']) is None): return cite(p['s'])      # an edition, or signs the list does not have
    s=sign(p.get('abbr') or ''); pg=re.sub(r'\s','',p.get('pages') or '').translate(DIG).replace('၊',', ')
    if p.get('short'): return (f"{p['vol']}." if p.get('vol') and re.match(r'[၀-၉]။',p['s']) else '')+pg+'.'
    return None if s is None else s+(' '+(f"{p['vol']}." if p.get('vol') else '')+pg if pg or p.get('vol') else '')+('.' if p['s'].endswith('။') else '')
def meaning(ab,vol=None):
    m=MEAN.get(ab,{}); return m.get(str(vol or '')) or next(iter(m.values()),'')
if __name__=='__main__':      # python3 tools/roman.py 'text with {pi:…} {cite:…}'
    def f(m): return (cite(m[2]) if m[1]=='cite' else roman(m[2],m[1]=='sa')) or m[2]
    print(re.sub(r'\{(pi|sa|cite|xref|my):([^{}]*)\}',f,' '.join(sys.argv[1:])))
