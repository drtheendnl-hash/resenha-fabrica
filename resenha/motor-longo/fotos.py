import pathlib,json
from PIL import Image,ImageFilter,ImageOps
C=pathlib.Path("cand"); O=pathlib.Path("w/f"); B=pathlib.Path("w/b"); O.mkdir(parents=True,exist_ok=True); B.mkdir(exist_ok=True)
nao="bot4 mam4 esc1 sos3 cdb7 bot2 tit3 esp2 cdb5 abe6 ceb1 nre1".split(); T={}
for p in sorted(C.glob("*.jpg")):
    k=p.stem
    if k in nao: continue
    im=ImageOps.exif_transpose(Image.open(p)).convert("RGB")
    if im.width>2560: im=im.resize((2560,round(im.height*2560/im.width)),Image.LANCZOS)
    im.save(O/f"{k}.jpg",quality=92); T[k]=im.size
    s=ImageOps.fit(im,(480,270),Image.LANCZOS).filter(ImageFilter.GaussianBlur(9)); s.save(B/f"{k}.jpg",quality=90)
json.dump(T,open("w/fotos.json","w")); open("w/fotos.js","w").write("window.TAM="+json.dumps(T)+";"); print(len(T))
