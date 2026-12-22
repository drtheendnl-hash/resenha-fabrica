// Motor v3 — peças prontas para cenas (regras, curiosidades, memes, notícia). Carregar DEPOIS do base.js:
//   <script src="../base.js"></script><script src="../pecas.js"></script>
// No fim da cena: iniciarPecas(['fla','pal', ...]) carrega fotos/<nome>.png|.jpg em FT e libera o render.
const FT={};
// foto de banco licenciado como fundo da cena (cobre a tela, zoom lento, escurecida para o texto ler bem); sem a foto, não desenha nada
function fundoFoto(n,u,esc=.55){
  const im=FT[n];if(!im)return false;const k=Math.max(W/im.width,H/im.height)*(1.04+.06*u),w=im.width*k,h=im.height*k;
  X.save();X.drawImage(im,(W-w)/2,(H-h)/2,w,h);X.fillStyle=`rgba(8,11,14,${esc})`;X.fillRect(0,0,W,H);
  const v=X.createLinearGradient(0,0,0,H);v.addColorStop(0,'rgba(8,11,14,.55)');v.addColorStop(.3,'rgba(8,11,14,0)');v.addColorStop(.7,'rgba(8,11,14,0)');v.addColorStop(1,'rgba(8,11,14,.65)');X.fillStyle=v;X.fillRect(0,0,W,H);X.restore();return true;}
function escudo(n,x,y,h,q=1,plate=true,alpha=1){
  if(q<=0)return;const im=FT[n];const s=back(q);X.save();X.translate(x,y);X.scale(s,s);X.globalAlpha=alpha;
  if(plate){X.shadowColor='rgba(0,0,0,.45)';X.shadowBlur=30;X.beginPath();X.arc(0,0,h*.6,0,7);X.fillStyle='rgba(242,241,234,.96)';X.fill();X.shadowBlur=0;}
  if(im){const k=Math.min(h*.9/im.width,h*.9/im.height);X.drawImage(im,-im.width*k/2,-im.height*k/2,im.width*k,im.height*k);}
  else txt(n.toUpperCase(),0,0,h*.36,K.noite);
  X.restore();
}
// retrato real (jogador, técnico, time, jogo): recorte arredondado da foto fotos/<n>, moldura colorida e legenda (nome). Sem a foto, cai no escudo 'alt' (se houver) ou no nome.
function retrato(n,x,y,w,h,q,legenda='',cor=K.am,alt=null,foco=.32){
  if(q<=0)return;const im=FT[n];const s=back(q);X.save();X.translate(x,y);X.scale(s,s);X.globalAlpha=cl(q*3);
  if(!im){X.restore();if(alt)escudo(alt,x,y,Math.min(w,h)*.8,q,true);if(legenda)txt(legenda,x,y+h/2+50,58,K.giz,{borda:10});return;}
  X.shadowColor='rgba(0,0,0,.55)';X.shadowBlur=40;rr(-w/2,-h/2,w,h,44,'#000');X.shadowBlur=0;
  X.save();X.beginPath();X.roundRect(-w/2,-h/2,w,h,44);X.clip();
  const k=Math.max(w/im.width,h/im.height),dw=im.width*k,dh=im.height*k;X.drawImage(im,-dw/2,-h/2-(dh-h)*foco,dw,dh);
  const g=X.createLinearGradient(0,h*.1,0,h/2);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(0,0,0,.7)');X.fillStyle=g;X.fillRect(-w/2,-h/2,w,h);X.restore();
  X.lineWidth=9;X.strokeStyle=cor;X.beginPath();X.roundRect(-w/2,-h/2,w,h,44);X.stroke();
  if(legenda)txt(legenda,0,h/2-52,Math.min(66,w/ (legenda.length*.62)),K.giz,{borda:10});
  X.restore();}
function plateCard(x,y,w,h,q=1,cor='rgba(12,16,19,.84)'){if(q<=0)return;X.save();X.globalAlpha=cl(q*2);rr(x,y,w,h,44,cor);X.lineWidth=5;X.strokeStyle='rgba(242,241,234,.28)';X.beginPath();X.roundRect(x,y,w,h,44);X.stroke();X.restore();}
function placarE(cx,cy,esc,a,b,ga,gb,q,na='',nb=''){
  if(q<=0)return;const s=esc*lerp(1.9,1,back(q));X.save();X.translate(cx,cy);X.scale(s,s);X.globalAlpha=cl(q*3);
  rr(-460,-170,920,340,44,'rgba(12,16,19,.86)');X.lineWidth=6;X.strokeStyle='rgba(242,241,234,.35)';X.beginPath();X.roundRect(-460,-170,920,340,44);X.stroke();
  escudo(a,-340,-20,150,1,true);escudo(b,340,-20,150,1,true);
  txt(String(ga),-110,-10,220,K.giz,{borda:16});txt('x',0,-10,100,'rgba(242,241,234,.6)');txt(String(gb),110,-10,220,K.giz,{borda:16});
  if(na)txt(na,-340,120,32,K.giz,{peso:800,esp:2});if(nb)txt(nb,340,120,32,K.giz,{peso:800,esp:2});
  X.restore();
}
function botao(x,y,w,h,s,cor,q,pulso=0){if(q<=0)return;const e=back(q)*(1+pulso);X.save();X.translate(x,y);X.scale(e,e);rr(-w/2,-h/2,w,h,h/2,cor);txt(s,0,4,h*.42,K.giz,{borda:8});X.restore();}
function texto(s,y,q,size,cor=K.giz,sub=0){if(q<=0)return;X.save();X.globalAlpha=cl(q*2.5);X.translate(W/2,lerp(y+sub,y,ease(q)));txt(s,0,0,size,cor,{borda:size*.14});X.restore();}
function etiqueta(s,y,q,cor,size=50){if(q<=0)return;X.save();X.globalAlpha=cl(q*2);X.font=`900 ${size}px ${F}`;const w=X.measureText(s).width+70;X.translate(W/2,y);X.scale(back(q),back(q));rr(-w/2,-size*.84,w,size*1.68,size*.84,cor);txt(s,0,2,size,K.giz,{esp:2});X.restore();}
// bola desenhada (não depende de fonte de emoji)
function bola(x,y,r,rot=0){X.save();X.translate(x,y);X.rotate(rot);X.beginPath();X.arc(0,0,r,0,7);X.fillStyle='#fff';X.fill();X.lineWidth=r*.12;X.strokeStyle='#111';X.stroke();
  X.fillStyle='#111';X.beginPath();for(let k=0;k<5;k++){const a=k*1.2566-1.5708;X.lineTo(Math.cos(a)*r*.38,Math.sin(a)*r*.38);}X.closePath();X.fill();X.restore();}
// bola "Telstar" (12 pentágonos pretos) em visão simplificada
function bolaTelstar(x,y,r,rot=0,q=1){if(q<=0)return;X.save();X.translate(x,y);X.scale(back(q),back(q));X.rotate(rot);X.shadowColor='rgba(0,0,0,.5)';X.shadowBlur=40;
  X.beginPath();X.arc(0,0,r,0,7);X.fillStyle='#F4F4F0';X.fill();X.shadowBlur=0;X.save();X.clip();X.fillStyle='#111';
  const pts=[[0,0,.3],[0,-.72,.24],[.68,-.22,.24],[.42,.6,.24],[-.42,.6,.24],[-.68,-.22,.24]];
  for(const [px,py,s] of pts){X.beginPath();for(let k=0;k<5;k++){const a=k*1.2566-1.5708+(px||py?Math.atan2(py,px)+1.5708:0);X.lineTo(px*r+Math.cos(a)*r*s,py*r+Math.sin(a)*r*s);}X.closePath();X.fill();}
  X.restore();X.lineWidth=r*.05;X.strokeStyle='#111';X.beginPath();X.arc(0,0,r,0,7);X.stroke();X.restore();}
function jogador(x,y,cor,borda,nome,q,r=40){if(q<=0)return;X.save();X.translate(x,y);X.scale(back(q),back(q));X.beginPath();X.arc(0,0,r,0,7);X.fillStyle=cor;X.fill();X.lineWidth=7;X.strokeStyle=borda;X.stroke();X.restore();if(nome)txt(nome,x,y+r+38,36,borda,{borda:8});}
// área do gol vista de cima (gol no topo), dentro de um cartão verde
function campo(q,legenda='ILUSTRAÇÃO DO LANCE',y0=290,h=700){
  if(q<=0)return;X.save();X.globalAlpha=cl(q*2);
  rr(90,y0,900,h,40,'rgba(14,92,52,.94)');
  X.save();X.beginPath();X.roundRect(90,y0,900,h,40);X.clip();for(let k=0;k<8;k+=2){X.fillStyle='rgba(255,255,255,.04)';X.fillRect(90,y0+50+k*100,900,100);}X.restore();
  X.lineWidth=5;X.strokeStyle='rgba(242,241,234,.75)';
  X.strokeRect(300,y0+50,480,300);X.strokeRect(430,y0+50,220,110);
  X.beginPath();X.arc(540,y0+350,95,.2*Math.PI,.8*Math.PI);X.stroke();
  X.lineWidth=14;X.strokeStyle=K.giz;X.beginPath();X.moveTo(470,y0+50);X.lineTo(610,y0+50);X.stroke();
  X.lineWidth=5;X.strokeStyle='rgba(242,241,234,.75)';X.beginPath();X.moveTo(90,y0+50);X.lineTo(990,y0+50);X.stroke();
  if(legenda)txt(legenda,W/2,y0+h-28,28,'rgba(242,241,234,.7)',{peso:800,esp:3});
  X.restore();}
function bz(p0,p1,p2,k){const m=1-k;return [m*m*p0[0]+2*m*k*p1[0]+k*k*p2[0],m*m*p0[1]+2*m*k*p1[1]+k*k*p2[1]];}
function rastro(p0,p1,p2,q,cor){const pts=[];for(let k=0;k<=30;k++){if(k/30>q)break;pts.push(bz(p0,p1,p2,k/30));}if(pts.length<2)return pts[0]||p0;
  X.save();X.setLineDash([16,14]);X.lineWidth=8;X.strokeStyle=cor;X.beginPath();pts.forEach((v,i)=>i?X.lineTo(v[0],v[1]):X.moveTo(v[0],v[1]));X.stroke();X.restore();return pts[pts.length-1];}
// seta animada
function seta(x1,y1,x2,y2,q,cor=K.am,w=14){if(q<=0)return;const e=ease(q),x=lerp(x1,x2,e),y=lerp(y1,y2,e),a=Math.atan2(y2-y1,x2-x1);
  X.save();X.strokeStyle=cor;X.fillStyle=cor;X.lineWidth=w;X.lineCap='round';X.beginPath();X.moveTo(x1,y1);X.lineTo(x,y);X.stroke();
  X.translate(x,y);X.rotate(a);X.beginPath();X.moveTo(w*1.6,0);X.lineTo(-w*1.4,-w*1.6);X.lineTo(-w*1.4,w*1.6);X.closePath();X.fill();X.restore();}
// veredito grande: VALE ✓ (verde) ou NÃO VALE ✗ (vermelho)
function veredito(ok,x,y,q,rotulo){if(q<=0)return;const s=lerp(2,1,back(q));X.save();X.translate(x,y);X.scale(s,s);X.globalAlpha=cl(q*3);
  const cor=ok?K.verdao:K.ver;X.shadowColor='rgba(0,0,0,.5)';X.shadowBlur=40;X.beginPath();X.arc(0,0,150,0,7);X.fillStyle=cor;X.fill();X.shadowBlur=0;
  X.strokeStyle=K.giz;X.lineWidth=30;X.lineCap='round';X.lineJoin='round';X.beginPath();
  if(ok){X.moveTo(-70,0);X.lineTo(-20,55);X.lineTo(75,-55);}else{X.moveTo(-60,-60);X.lineTo(60,60);X.moveTo(60,-60);X.lineTo(-60,60);}X.stroke();
  X.restore();if(rotulo)carimbo(rotulo,x,y+230,q,ok?K.gram:K.ver,96,-.04);}
// cartão "Livro de Regras · Regra N"
function livro(regra,titulo,y,q){if(q<=0)return;const e=ease(q);X.save();X.globalAlpha=cl(q*2);X.translate(0,lerp(40,0,e));
  rr(130,y-110,820,220,30,'#F2EBD9');rr(130,y-110,40,220,20,'#8B2E2E');
  txt('📖 LIVRO DE REGRAS · IFAB',560,y-55,30,'#6B5A3A',{peso:800,esp:3});
  txt(regra,560,y+5,64,'#1A1A1A');txt(titulo,560,y+65,36,'#8B2E2E',{peso:800,esp:2});X.restore();}
// mão erguida mostrando N dedos (contagem do árbitro)
function mao(n,x,y,q,cor='#F2C6A0'){if(q<=0)return;X.save();X.translate(x,y);X.scale(back(q),back(q));X.fillStyle=cor;X.strokeStyle='#5A3A22';X.lineWidth=6;
  X.beginPath();X.roundRect(-90,-20,180,190,50);X.fill();X.stroke();
  const dedos=[[-70,-20,-.35],[-30,-60,-.1],[10,-70,0],[50,-60,.12],[88,20,.9]];
  dedos.forEach(([dx,dy,a],k)=>{const up=k<4?k<n:n>=5;X.save();X.translate(dx,dy);X.rotate(a);X.beginPath();X.roundRect(-18,up?-120:-35,36,up?130:45,18);X.fill();X.stroke();X.restore();});
  X.restore();}
// contagem regressiva em anel (ex.: 5 segundos)
function contagem(total,t0,t,x,y,q,cor=K.ver){if(q<=0)return;const rest=Math.max(0,total-(t-t0)),n=Math.ceil(rest);X.save();X.translate(x,y);X.scale(back(q),back(q));
  X.beginPath();X.arc(0,0,130,0,7);X.fillStyle='rgba(12,16,19,.9)';X.fill();X.lineWidth=18;X.strokeStyle='rgba(242,241,234,.2)';X.stroke();
  X.beginPath();X.arc(0,0,130,-Math.PI/2,-Math.PI/2+2*Math.PI*(rest/total));X.strokeStyle=cor;X.stroke();
  txt(String(n),0,8,150,rest<=0?cor:K.giz);X.restore();return rest;}
// card de meme: emoji grande + legenda ("tipo de ...")
function memeCard(emojiTxt,titulo,sub,y,q,cor=K.am){if(q<=0)return;const e=back(q);X.save();X.translate(W/2,y);X.scale(e,e);
  rr(-440,-230,880,460,50,'rgba(12,16,19,.86)');X.lineWidth=6;X.strokeStyle=cor;X.beginPath();X.roundRect(-440,-230,880,460,50);X.stroke();
  X.font=`170px "Noto Color Emoji", sans-serif`;X.textAlign='center';X.textBaseline='middle';X.fillText(emojiTxt,0,-70);
  txt(titulo,0,95,70,cor,{borda:10});if(sub)txt(sub,0,170,40,K.giz,{peso:800,borda:8});X.restore();}
// ---------- CTA final automático (kit.py injeta window.CTA_FINAL = {tipo, fala}) ----------
function iconeCTA(tipo,x,y,q,t,destaque){if(q<=0)return;const e=back(q)*(destaque?1+.06*Math.sin(t*9):1);X.save();X.translate(x,y);X.scale(e,e);
  const cor={curtir:K.azul,seguir:K.ver,compartilhar:K.verdao}[tipo];X.shadowColor='rgba(0,0,0,.5)';X.shadowBlur=30;X.beginPath();X.arc(0,0,105,0,7);X.fillStyle=cor;X.fill();X.shadowBlur=0;
  X.font='110px "Noto Color Emoji", sans-serif';X.textAlign='center';X.textBaseline='middle';X.fillText({curtir:'👍',seguir:'🔔',compartilhar:'📲'}[tipo],0,6);X.restore();
  txt({curtir:'CURTE',seguir:'SEGUE',compartilhar:'COMPARTILHA'}[tipo],x,y+150,44,destaque?K.am:K.giz,{borda:8});}
function cenaCTA(t,l,u){
  const c=window.CTA_FINAL||{tipo:'todos'};fundo(t,'rgba(255,65,51,.4)');selo(p(u,0,.06),'AJUDA O RESENHA FC',K.ver,170);
  const tipos=['curtir','seguir','compartilhar'],xs=[220,540,860];
  tipos.forEach((k,i)=>iconeCTA(k,xs[i],560,p(u,.06+i*.08,.16+i*.08),t,c.tipo==='todos'||c.tipo===k));
  const titulo={seguir:'SEGUE O CANAL',curtir:'DEIXA O LIKE',compartilhar:'MANDA PRO PARÇA',todos:'CURTE · SEGUE · COMPARTILHA'}[c.tipo]||'SEGUE O CANAL';
  texto(titulo,900,p(u,.3,.4),c.tipo==='todos'?62:96,K.am,24);
  const g=p(u,.46,.56);if(g>0){X.save();X.globalAlpha=cl(g*2);X.translate(W/2,1050);X.scale(back(g),back(g));rr(-380,-52,760,104,52,K.verdao);txt('É DE GRAÇA · NÃO PRECISA DE CARTÃO',0,3,38,K.giz,{peso:900});X.restore();}
  if(c.tipo==='seguir'||c.tipo==='todos'){const b=p(u,.62,.72);if(b>0){X.save();X.translate(W/2,1220);X.scale(back(b)*(1+.04*Math.sin(t*8)),back(b)*(1+.04*Math.sin(t*8)));rr(-230,-62,460,124,62,'#FF0000');txt('INSCREVER-SE',0,4,48,'#fff');X.restore();}}
  rodape();}
// ---------- v3.1: peças de transmissão esportiva ----------
// tabela(): classificação animada. linhas = [{pos,cod,nome,pts,dest}] (dest: 1 destaca a linha do time em foco).
// zona = posição a partir da qual é rebaixamento (padrão 17): a linha do Z4 acende em vermelho quando q chega a 1.
// Cada linha entra em cascata; troca=[codA,codB] faz os dois times trocarem de lugar com animação (qT de 0 a 1).
function tabela(linhas,y,q,{zona=17,qZ=0,qT=0,troca=null,alt=96,larg=920,x=80}={}){
  if(q<=0)return;const n=linhas.length;X.save();
  plateCard(x-24,y-70,larg+48,n*alt+120,q);
  X.globalAlpha=cl(q*2);txt('CLASSIFICAÇÃO',W/2,y-22,38,K.am,{esp:6,borda:6});
  const posY=i=>y+34+i*alt;
  linhas.forEach((r,i)=>{
    const e=ease(p(q,.12+i*.045,.4+i*.045));if(e<=0)return;
    let yy=posY(i);
    if(troca&&qT>0){const ia=linhas.findIndex(l=>l.cod===troca[0]),ib=linhas.findIndex(l=>l.cod===troca[1]);
      if(i===ia)yy=lerp(posY(ia),posY(ib),ease(qT));else if(i===ib)yy=lerp(posY(ib),posY(ia),ease(qT));}
    const zr=(r.pos>=zona);X.save();X.globalAlpha=e;X.translate(lerp(-120,0,e),0);
    rr(x,yy,larg,alt-12,22,r.dest?'rgba(255,210,31,.22)':(zr&&qZ>0?`rgba(255,65,51,${.22*qZ})`:'rgba(242,241,234,.08)'));
    if(r.dest){X.lineWidth=4;X.strokeStyle=K.am;X.beginPath();X.roundRect(x,yy,larg,alt-12,22);X.stroke();}
    txt(String(r.pos),x+54,yy+(alt-12)/2+4,46,zr&&qZ>0?K.ver:K.giz,{borda:6});
    escudo(r.cod,x+150,yy+(alt-12)/2,64,1,true);
    txt(r.nome,x+210,yy+(alt-12)/2+3,40,K.giz,{al:'left',peso:800,borda:6});
    txt(String(r.pts),x+larg-44,yy+(alt-12)/2+4,52,r.dest?K.am:K.giz,{al:'right',borda:6});
    X.restore();});
  if(qZ>0){const iz=linhas.findIndex(r=>r.pos>=zona);if(iz>0){const ly=posY(iz)-6,w=larg*ease(qZ);
    X.save();X.shadowColor=K.ver;X.shadowBlur=26;X.fillStyle=K.ver;X.fillRect(x,ly-3,w,6);X.restore();
    if(qZ>.5){X.save();X.globalAlpha=cl((qZ-.5)*3);rr(x+larg*.62-52,ly-22,104,44,22,K.ver);txt('Z4',x+larg*.62,ly+2,32,K.giz,{esp:3});X.restore();}}}
  X.restore();
}
// placarTV(): placar fixo no estilo de transmissão (canto superior): escudo, sigla, gols e tempo. q entra deslizando.
function placarTV(a,b,sa,sb,ga,gb,tempo,q,y=250){
  if(q<=0)return;const e=ease(q);X.save();X.translate(lerp(-800,0,e),0);
  rr(40,y,760,104,18,'rgba(12,16,19,.92)');X.fillStyle=K.am;X.fillRect(40,y,10,104);
  escudo(a,112,y+52,58,1,true);txt(sa,186,y+56,38,K.giz,{al:'left',peso:900,borda:4});
  txt(String(ga),372,y+56,56,K.giz,{borda:4});txt('-',422,y+54,40,'rgba(242,241,234,.6)');txt(String(gb),472,y+56,56,K.giz,{borda:4});
  txt(sb,526,y+56,38,K.giz,{al:'left',peso:900,borda:4});escudo(b,730,y+52,58,1,true);
  rr(40,y+104,320,44,0,K.am);txt(tempo,200,y+128,30,K.noite,{peso:900,esp:2});X.restore();
}
// barraComparar(): duas barras que crescem lado a lado (ex.: pontos, gols, posse). Valores absolutos; max define a escala.
function barraComparar(y,rotA,rotB,va,vb,max,q,corA=K.azul,corB=K.ver,unid=''){
  if(q<=0)return;const e=ease(q);X.save();X.globalAlpha=cl(q*2);
  const lw=420;rr(80,y,lw,70,35,'rgba(242,241,234,.1)');rr(80+lw,y,lw,70,35,'rgba(242,241,234,.1)');
  rr(80+lw-Math.max(60,lw*va/max*e),y,Math.max(60,lw*va/max*e),70,35,corA);rr(80+lw,y,Math.max(60,lw*vb/max*e),70,35,corB);
  txt(contar(va,q)+unid,80+lw-24,y+37,44,K.giz,{al:'right',borda:6});txt(contar(vb,q)+unid,80+lw+24,y+37,44,K.giz,{al:'left',borda:6});
  txt(rotA,80+lw/2,y-34,34,K.giz,{peso:800,borda:6});txt(rotB,80+lw*1.5,y-34,34,K.giz,{peso:800,borda:6});X.restore();
}
function iniciarPecas(lista){
  if(window.CTA_FINAL&&typeof CENAS!=='undefined'){CENAS.push(cenaCTA);LEG.push([CTA_FINAL.fala,{seguir:'segue',curtir:'like',compartilhar:'manda'}[CTA_FINAL.tipo]||'graça']);}
  window.DUR=RR[RR.length-1];montaBlocos();
  const carrega=n=>new Promise(r=>{const tenta=(ext)=>{const i=new Image();i.onload=()=>{FT[n]=i;r()};i.onerror=()=>ext==='png'?tenta('jpg'):r();i.src='fotos/'+n+'.'+ext;};tenta('png');});
  Promise.all([document.fonts.ready,...lista.map(carrega)]).then(()=>{draw(0);window.PRONTO=true;});
}
// ---------- v3.2 (22/12/2026): edição variada (auditoria de 22/12) ----------
// fotoInteira(): a FOTO INTEIRA aparece (sem cortar em meio corpo). Atrás, a mesma foto desfocada cobrindo a tela; na frente, a foto
// inteira com câmera lenta (zoom z0→z1 e deriva dx/dy em px). y = centro vertical da foto na tela. Sem a foto, cai no escudo 'alt'.
function fotoInteira(n,u,{z0=1,z1=1.08,dx=0,dy=0,y=H*.47,larg=W,borda=false,alt=null}={}){
  const im=FT[n];if(!im){if(alt)escudo(alt,W/2,y,420,1,true);return false;}
  const kc=Math.max(W/im.width,H/im.height)*1.12;X.save();X.filter='blur(28px) brightness(.45)';
  X.drawImage(im,(W-im.width*kc)/2,(H-im.height*kc)/2,im.width*kc,im.height*kc);X.restore();
  const z=lerp(z0,z1,ease(u)),k=Math.min(larg/im.width,(H*.62)/im.height)*z,w=im.width*k,h=im.height*k;
  const x=(W-w)/2+dx*u,yy=y-h/2+dy*u;X.save();X.shadowColor='rgba(0,0,0,.6)';X.shadowBlur=50;X.drawImage(im,x,yy,w,h);X.restore();
  if(borda){X.save();X.lineWidth=6;X.strokeStyle='rgba(242,241,234,.8)';X.strokeRect(x,yy,w,h);X.restore();}
  return true;}
// fotoCheia(): foto cobrindo a tela toda (recorte), com foco (fx,fy de 0 a 1) e zoom que andam durante o plano. Para fotos verticais ou de rosto.
function fotoCheia(n,u,{z0=1,z1=1.15,fx0=.5,fy0=.05,fx1=.5,fy1=.05}={}){
  const im=FT[n];if(!im)return false;const z=lerp(z0,z1,ease(u)),fx=lerp(fx0,fx1,u),fy=lerp(fy0,fy1,u);
  const k=Math.max(W/im.width,H/im.height)*z,dw=im.width*k,dh=im.height*k;X.drawImage(im,-(dw-W)*fx,-(dh-H)*fy,dw,dh);return true;}
// planos(): uma cena com vários planos (corte seco + pulinho de zoom). lista = [[fração_de_início, função(u_do_plano)], ...]
function planos(u,lista){let i=0;while(i<lista.length-1&&u>=lista[i+1][0])i++;const a=lista[i][0],b=i<lista.length-1?lista[i+1][0]:1,uu=p(u,a,b);
  X.save();if(i>0){const s=1+((window.EDIT&&EDIT.pulo)??.07)*(1-ease(p(u,a,a+.08)));X.translate(W/2,H/2);X.scale(s,s);X.translate(-W/2,-H/2);}
  X.fillStyle=K.noite;X.fillRect(0,0,W,H);lista[i][1](uu);X.restore();}
// véu só no alto e embaixo (imagem limpa no meio)
function veuLeve(){const g=X.createLinearGradient(0,0,0,H);g.addColorStop(0,'rgba(8,11,14,.7)');g.addColorStop(.2,'rgba(8,11,14,.05)');g.addColorStop(.65,'rgba(8,11,14,0)');g.addColorStop(.9,'rgba(8,11,14,.5)');g.addColorStop(1,'rgba(8,11,14,.8)');X.fillStyle=g;X.fillRect(0,0,W,H);}
// placar/marcador pequeno no canto (como na TV), no lugar do selo
function bugTV(s,y=150,x=40){const E=window.EDIT||{};X.save();X.font=`900 46px ${F}`;const w=X.measureText(s).width+80;if(E.bug==='dir')x=W-w-40;
  rr(x,y-48,w,96,E.bugRaio??48,E.bugFundo||'rgba(10,13,16,.8)');if(E.bugBorda){X.lineWidth=5;X.strokeStyle=E.bugBorda;X.beginPath();X.roundRect(x,y-48,w,96,E.bugRaio??48);X.stroke();}txt(s,x+w/2,y+3,46,E.bugTxt||K.giz);X.restore();}
// manchete que bate na tela (escala 1,25→1)
function manchete(s,y,q,cor=K.giz,size=112){if(q<=0)return;const E=window.EDIT||{};if(cor===K.am&&E.cor)cor=E.cor;X.save();X.globalAlpha=cl(q*3);
  if(E.manchete==='esquerda'){X.translate(lerp(-300,0,ease(q)),0);X.font=`900 ${size}px ${F}`;const w=Math.min(X.measureText(s).width,980);txt(s,60,y,size*Math.min(1,980/X.measureText(s).width),cor,{al:'left',borda:22});X.fillStyle=E.cor||K.am;X.fillRect(60,y+size*.62,Math.min(w,980)*ease(q),12);}
  else if(E.manchete==='faixa'){X.font=`900 ${size}px ${F}`;const k=Math.min(1,960/X.measureText(s).width),w=X.measureText(s).width*k+80;X.translate(W/2,y);X.rotate(-.03);X.scale(lerp(.6,1,back(q)),lerp(.6,1,back(q)));
    rr(-w/2,-size*.72,w,size*1.44,14,cor===K.giz?'rgba(10,13,16,.88)':cor);txt(s,0,4,size*k,cor===K.giz?K.giz:K.noite);}
  else{X.font=`900 ${size}px ${F}`;const k=Math.min(1,980/X.measureText(s).width),e=lerp(1.25,1,ease(q));X.translate(W/2,y);X.scale(e,e);txt(s,0,0,size*k,cor,{borda:22});}X.restore();}
// etiqueta de mercado: "NEGOCIA", "PROPOSTA", "OFICIAL" (só use OFICIAL com anúncio do clube)
function statusMercado(s,cor,y,q){if(q<=0)return;const e=back(q);X.save();X.translate(W/2,y);X.rotate(-.05);X.scale(e,e);X.font=`900 84px ${F}`;const w=X.measureText(s).width+90;
  rr(-w/2,-64,w,128,20,cor);txt(s,0,4,84,K.giz);X.restore();}
// fecho leve: pergunta + botão SEGUIR pequeno sobre a última imagem (troca o cartão de CTA de 6 s)
function fechoLeve(t,u,l1,l2='COMENTA AÍ 👇',y=520){const q=p(u,.05,.25);if(q>0){X.save();X.translate(W/2,y);X.scale(back(q),back(q));rr(-450,-120,900,240,56,'rgba(10,13,16,.86)');
  X.lineWidth=6;X.strokeStyle=K.am;X.beginPath();X.roundRect(-450,-120,900,240,56);X.stroke();txt(l1,0,-36,Math.min(70,1500/l1.length),K.am);txt(l2,0,60,62,K.giz);X.restore();}
  const b=p(u,.35,.5);if(b>0){X.save();X.translate(W/2,y+260);const s=back(b)*(1+.04*Math.sin(t*8));X.scale(s,s);rr(-250,-62,500,124,62,'#FF0000');txt('SEGUIR',0,4,58,'#fff');X.restore();}}

// ---------- v3.3 (22/12/2026): variações de edição + peças do estudo de formatos ----------
// EDIT = preset de edição. Escolha um por vídeo com usarEdicao('tv'|'neon'|'jornal'|'raiz') ANTES de iniciarPecas, e nunca repita o do vídeo anterior.
// Muda cor de destaque, legenda (caixa escura x contorno), manchete (centro, esquerda com sublinhado, faixa inclinada), lado do marcador e o pulo no corte.
const EDICOES={
  tv:    {cor:K.am,  destaque:K.am,  ativa:K.am,  legenda:'caixa',   manchete:'centro',  bug:'esq', legTam:88, pulo:.07},
  neon:  {cor:'#39FF88',destaque:'#39FF88',ativa:'#39FF88',txtDestaque:K.noite,legenda:'contorno',manchete:'faixa',bug:'dir',bugBorda:'#39FF88',legTam:96,pulo:.1},
  jornal:{cor:'#FF4133',destaque:'#FF4133',ativa:'#FFFFFF',txtDestaque:'#FFFFFF',legenda:'caixa',faixaLeg:'rgba(255,255,255,.12)',manchete:'esquerda',bug:'esq',bugRaio:10,bugFundo:'#FF4133',legTam:80,pulo:.04},
  raiz:  {cor:'#2F6BFF',destaque:'#FFD21F',ativa:'#FFD21F',legenda:'contorno',manchete:'faixa',bug:'dir',bugRaio:12,bugFundo:'rgba(47,107,255,.9)',legTam:92,pulo:.12}};
function usarEdicao(n){window.EDIT=Object.assign({nome:n},EDICOES[n]||EDICOES.tv);return window.EDIT;}
// transferência (formato "giro do mercado"): escudo de origem ››› escudo de destino + tarja com o nome. stat: 'NEGOCIA' | 'PROPOSTA' | 'OFICIAL' (opcional)
function transferencia(escA,escB,nome,y,q,t=0,stat=null){if(q<=0)return;const E=window.EDIT||{},c=E.cor||K.am;
  escudo(escA,W/2-260,y,170,p(q,0,.4),true);escudo(escB,W/2+260,y,170,p(q,.3,.7),true);
  for(let i=0;i<3;i++){const a=p(q,.2+i*.1,.4+i*.1),pis=.5+.5*Math.sin(t*8-i*1.2);if(a<=0)continue;X.save();X.globalAlpha=a*(.45+.55*pis);X.translate(W/2-70+i*70,y);X.beginPath();X.moveTo(-22,-38);X.lineTo(18,0);X.lineTo(-22,38);X.lineWidth=16;X.lineCap='round';X.lineJoin='round';X.strokeStyle=c;X.stroke();X.restore();}
  const qn=p(q,.55,.85);if(qn>0&&nome){X.save();X.globalAlpha=cl(qn*2);X.font=`900 64px ${F}`;const w=X.measureText(nome.toUpperCase()).width+70;X.translate(W/2,y+170);X.scale(back(qn),back(qn));rr(-w/2,-50,w,100,12,c);txt(nome.toUpperCase(),0,4,64,K.noite);X.restore();}
  if(stat)statusMercado(stat,stat==='OFICIAL'?K.verdao:(stat==='PROPOSTA'?K.azul:K.ver),y-200,p(q,.7,1));}
// quiz em 4 quadros (formato "quiz"): fotos[4] = nomes em FT, rot[4] = legenda de cada quadro, escolha = índice que acende no fim (ou -1)
function grade4(fotos,rot,u,escolha=-1,qEsc=0){const w=W/2,h=H/2,esc=[].concat(escolha).filter(v=>v>=0);fotos.forEach((n,i)=>{const x=(i%2)*w,y=Math.floor(i/2)*h,im=FT[n];X.save();X.beginPath();X.rect(x,y,w,h);X.clip();
    X.fillStyle='#111';X.fillRect(x,y,w,h);if(im){const k=Math.max(w/im.width,h/im.height)*(1.02+.05*u),dw=im.width*k,dh=im.height*k;X.drawImage(im,x+(w-dw)/2,y-(dh-h)*.08,dw,dh);}
    if(esc.length&&qEsc>0&&!esc.includes(i)){X.fillStyle=`rgba(0,0,0,${.65*qEsc})`;X.fillRect(x,y,w,h);}X.restore();
    if(rot&&rot[i])txt(rot[i],x+w/2,y+h-80,Math.min(58,900/rot[i].length),K.giz,{borda:12});});
  X.fillStyle=K.noite;X.fillRect(W/2-5,0,10,H);X.fillRect(0,H/2-5,W,10);
  esc.forEach(e=>{if(qEsc<=0)return;const x=(e%2)*w,y=Math.floor(e/2)*h;X.save();X.globalAlpha=qEsc;X.lineWidth=16;X.strokeStyle=(window.EDIT&&EDIT.cor)||K.am;X.strokeRect(x+8,y+8,w-16,h-16);X.restore();});}
// cronômetro digital no centro (00:05 → 00:00), para o quiz
function cronometro(total,t0,t,q,x=W/2,y=H/2){if(q<=0)return;const rest=Math.max(0,total-(t-t0)),s=Math.ceil(rest),c=(window.EDIT&&EDIT.cor)||'#39FF88';X.save();X.translate(x,y);X.scale(back(q),back(q));
  rr(-190,-80,380,160,30,'rgba(10,13,16,.92)');txt('00:'+String(s).padStart(2,'0'),0,6,110,rest<=1.01?K.ver:c);X.restore();return rest;}
// cartões da rodada (formato "rodada em gráfico"): jogos = [[escA,'NOME A',escB,'NOME B'], ...]; entram um por um ao longo de u
function rodadaCards(jogos,y0,u,alt=150){jogos.forEach(([a,na,b,nb],i)=>{const q=p(u,i*.12,i*.12+.18);if(q<=0)return;const y=y0+i*alt;X.save();X.globalAlpha=cl(q*2);X.translate(lerp(W,0,ease(q)),0);
    rr(70,y-58,940,116,22,'rgba(242,241,234,.95)');escudo(a,170,y,90,1,false);escudo(b,910,y,90,1,false);
    txt(na,360,y+3,Math.min(44,300/(na.length*.62)),K.noite);txt('×',540,y+2,60,(window.EDIT&&EDIT.cor)||K.ver);txt(nb,720,y+3,Math.min(44,300/(nb.length*.62)),K.noite);X.restore();});}
