"""Pacote de publicação do longo: python3 pacote.py <roteiro> <trabalho> <cand.json> [video.mp4 capa.jpg]
→ creditos.md e resenha/publicar/<id>.json (com o vídeo cortado em pedaços de 90 MB, que o publicar.py remonta)"""
import hashlib, importlib.util, json, pathlib, re, shutil, sys
from urllib.parse import urlparse
rot = pathlib.Path(sys.argv[1]).resolve(); W = pathlib.Path(sys.argv[2]); cand = json.loads(pathlib.Path(sys.argv[3]).read_text())
sp = importlib.util.spec_from_file_location("roteiro", rot / "roteiro.py"); R = importlib.util.module_from_spec(sp); sp.loader.exec_module(R)
TP = json.loads((W / "tempos.json").read_text()); js = (rot / "cenas.js").read_text() + (rot / "capa.js").read_text(); P = R.PUBLICA
usadas = [k for k in cand if re.search(rf"'{re.escape(k)}'", js) and (W / "f" / f"{k}.jpg").exists()]
NOME = {"90min.com": "90min", "abcdoabc.com.br": "ABC do ABC", "abola.pt": "A Bola", "acritica.net": "A Crítica", "agenciabrasil.ebc.com.br": "Agência Brasil", "aljazeera.com": "Al Jazeera", "band.com.br": "Band", "bemparana.com.br": "Bem Paraná",
 "blogs.correiobraziliense.com.br": "Correio Braziliense", "correiobraziliense.com.br": "Correio Braziliense", "br.bolavip.com": "Bolavip", "buenosairesherald.com": "Buenos Aires Herald", "cbf.com.br": "CBF", "cnnbrasil.com.br": "CNN Brasil", "cnnespanol.cnn.com": "CNN en Español",
 "dgabc.com.br": "Diário do Grande ABC", "diariodepernambuco.com.br": "Diario de Pernambuco", "diariodonordeste.verdesmares.com.br": "Diário do Nordeste", "diariodopara.com.br": "Diário do Pará", "dn.pt": "Diário de Notícias", "euronews.com": "Euronews", "flashscore.com.br": "Flashscore",
 "folhape.com.br": "Folha de Pernambuco", "folhavitoria.com.br": "Folha Vitória", "gazetadopovo.com.br": "Gazeta do Povo", "m.imirante.com": "Imirante", "istoe.com.br": "IstoÉ", "itatiaia.com.br": "Itatiaia", "jb.com.br": "Jornal do Brasil", "jornaldebrasilia.com.br": "Jornal de Brasília",
 "jornaldocomercio.com": "Jornal do Comércio", "jovempan.com.br": "Jovem Pan", "lance.com.br": "Lance!", "mais.opovo.com.br": "O Povo", "ncnews.com.br": "NC News", "oliberal.com": "O Liberal", "primicias.ec": "Primicias", "telemundo.com": "Telemundo", "terra.com.br": "Terra",
 "tribunadejundiai.com.br": "Tribuna de Jundiaí", "trivela.com.br": "Trivela", "tupi.fm": "Super Rádio Tupi"}
dom = {urlparse(cand[k]["url"]).netloc.replace("www.", "") for k in usadas}; sites = sorted({NOME.get(d, d) for d in dom})
(rot / "creditos.md").write_text("# Créditos das fotos\n\nFoto principal das matérias citadas; crédito ao veículo e ao autor indicado na página.\n\n" + "\n".join(f"- {k}: {cand[k]['url']}" for k in usadas) + "\n")
cap = "\n".join(f"{int(c['ini']) // 60}:{int(c['ini']) % 60:02d} {'Abertura' if not c['titulo'] else c['titulo']}" for c in TP["caps"])
desc = P["texto"].replace("{capitulos}", cap).replace("{fotos}", ", ".join(sites)); assert len(desc) < 4900, len(desc)
D = dict(id=P["id"], tipo="longo", partes=[], sha256="", capa=f"resenha/publicar/{P['id']}-capa.jpg", titulo=P["titulo"], descricao=desc, tags=P["tags"], quando=P["quando"], comentario=P["comentario"], status="aguardando")
out = rot.parent / "publicar" / f"{P['id']}.json"; out.parent.mkdir(exist_ok=True)
if len(sys.argv) > 5:
    b = pathlib.Path(sys.argv[4]).read_bytes(); t = 90_000_000; D["sha256"] = hashlib.sha256(b).hexdigest()
    for i in range(0, len(b), t): x = out.parent / f"{P['id']}.mp4.{i // t:02d}"; x.write_bytes(b[i:i + t]); D["partes"].append(f"resenha/publicar/{x.name}")
    shutil.copy(sys.argv[5], out.parent / f"{P['id']}-capa.jpg")
out.write_text(json.dumps(D, ensure_ascii=False, indent=1) + "\n"); print(desc); print(len(desc), "caracteres;", len(usadas), "fotos")
