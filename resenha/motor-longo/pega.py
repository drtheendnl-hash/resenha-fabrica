import urllib.request, urllib.parse, re, html, json, sys, pathlib, concurrent.futures as cf, io
from PIL import Image
UA={"User-Agent":"Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36","Accept-Language":"pt-BR,pt;q=0.9","Accept":"text/html,*/*"}
L=[l.split() for l in open(sys.argv[1]).read().strip().splitlines() if l.strip() and not l.startswith('#')]
out=pathlib.Path('cand')
def g(u,h={}):
    return urllib.request.urlopen(urllib.request.Request(u,headers={**UA,**h}),timeout=25).read()
def um(a):
    n,u=a
    try:
        p=g(u).decode('utf-8','ignore'); c=[];alt=[];tit=''
        for m in re.finditer(r'<meta[^>]+>',p,re.I):
            t=m.group(0); k=re.search(r'(?:property|name|itemprop)=["\']([^"\']+)',t,re.I); v=re.search(r'content=(["\'])(.*?)\1',t,re.I|re.S)
            if not k or not v: continue
            k=k.group(1).lower();v=html.unescape(v.group(2))
            if k in('og:image','twitter:image','og:image:secure_url','og:image:url','image'): c.append(v)
            if k in('og:image:alt','twitter:image:alt'): alt.append(v)
            if k=='og:title': tit=v
        cap=re.findall(r'<figcaption[^>]*>(.*?)</figcaption>',p,re.S|re.I)[:2]
        cap=[re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','',x))).strip()[:200] for x in cap]
        best=None
        for i in dict.fromkeys(c):
            i=urllib.parse.urljoin(u,i)
            try: b=g(i,{"Referer":u,"Accept":"image/*"}); im=Image.open(io.BytesIO(b)).convert('RGB')
            except Exception as e: continue
            if best is None or im.width>best[0].width: best=(im,i)
        if not best: return n,u,None,tit,alt,cap
        best[0].save(out/f'{n}.jpg',quality=92)
        return n,u,best[0].size,tit,alt[:1],cap
    except Exception as e: return n,u,'ERRO '+str(e)[:60],'',[],[]
M=json.load(open('cand.json')) if pathlib.Path('cand.json').exists() else {}
with cf.ThreadPoolExecutor(6) as ex:
    for r in ex.map(um,L):
        n,u,sz,tit,alt,cap=r; M[n]=dict(url=u,size=sz,tit=tit,alt=alt,cap=cap)
        print(n,sz,'|',tit[:80],'|',(alt or [''])[0][:70],'|',(cap or [''])[0][:120])
json.dump(M,open('cand.json','w'),ensure_ascii=False,indent=1)
