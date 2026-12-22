// Motor Resenha FC v3 (22/11/2026) — base do v2 + transições entre cenas, punch-in, tremor nos impactos,
// barra de progresso, grão/vinheta e legenda com palavra-chave em caixa. Compatível com as cenas do v2.
// Cada cena define: RR (tempos), VZ (falas), LEG, CENAS, FOTOS, VIDSEG (trechos com vídeo de fundo).
// Opcionais da cena: ACENTO (cor por cena, usada na transição), TRANS (estilo por fronteira: 'faixa'|'flash'|'glitch'|'corte'),
// IMP (tempos de impacto → tremor; o monta.py injeta entre /*IMP*/ e /*FIMIMP*/), PUNCH=false desliga o punch-in.
const C=document.getElementById('c'),X=C.getContext('2d');
const W=1080,H=1920;
const K={noite:'#0C1013',giz:'#F2F1EA',am:'#FFD21F',ver:'#FF4133',gram:'#47D16C',verdao:'#0B8A4B',fla:'#E21B2C',ouro:'#E8B931',cinza:'#5B636B',azul:'#2F6BFF'};
const F='"Inter Display", Inter, sans-serif';
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));
const ease=t=>{t=cl(t);return 1-Math.pow(1-t,3)};
const back=t=>{t=cl(t);const c1=1.70158,c3=c1+1;return 1+c3*Math.pow(t-1,3)+c1*Math.pow(t-1,2)};
const lerp=(a,b,t)=>a+(b-a)*t;
const p=(t,a,b)=>cl((t-a)/(b-a));
let SEG=0;
window.OVERLAY=window.OVERLAY||false; // true no render com vídeo: trechos de VIDSEG ficam transparentes

function txt(s,x,y,size,cor,{al='center',peso=900,borda=0,bcor='#000',esp=0}={}){
  X.font=`${peso} ${size}px ${F}`;X.textAlign=al;X.textBaseline='middle';X.letterSpacing=(esp||0)+'px';
  if(borda){X.lineJoin='round';X.lineWidth=borda;X.strokeStyle=bcor;X.strokeText(s,x,y);}
  X.fillStyle=cor;X.fillText(s,x,y);
}
function rr(x,y,w,h,r,cor){X.beginPath();X.roundRect(x,y,w,h,r);X.fillStyle=cor;X.fill();}
function temVideo(){return window.OVERLAY&&typeof VIDSEG!=="undefined"&&VIDSEG.includes(SEG);}
function fundo(t,tom){
  if(temVideo()){
    X.clearRect(0,0,W,H);
    X.fillStyle='rgba(12,16,19,.30)';X.fillRect(0,0,W,H);
    const g=X.createLinearGradient(0,0,0,H);g.addColorStop(0,'rgba(12,16,19,.75)');g.addColorStop(.3,'rgba(12,16,19,.1)');g.addColorStop(.7,'rgba(12,16,19,.15)');g.addColorStop(1,'rgba(12,16,19,.85)');X.fillStyle=g;X.fillRect(0,0,W,H);
    const r=X.createRadialGradient(W/2,H*.42,40,W/2,H*.42,1000);r.addColorStop(0,tom.replace(/[\d.]+\)$/,m=>(parseFloat(m)*.5)+')'));r.addColorStop(1,'rgba(12,16,19,0)');X.fillStyle=r;X.fillRect(0,0,W,H);
    return;
  }
  X.fillStyle=K.noite;X.fillRect(0,0,W,H);
  const g=X.createRadialGradient(W/2,H*.42,40,W/2,H*.42,1100);g.addColorStop(0,tom);g.addColorStop(1,'rgba(12,16,19,0)');X.fillStyle=g;X.fillRect(0,0,W,H);
  X.save();X.globalAlpha=.06;X.strokeStyle=K.giz;X.lineWidth=2;const off=(t*60)%80;
  for(let i=-H;i<W+H;i+=80){X.beginPath();X.moveTo(i+off,0);X.lineTo(i+off-H*.6,H);X.stroke();}X.restore();
}
function fotoFundo(im,t,alpha=.45,yc=.45,filtro=''){
  if(!im||temVideo())return;X.save();X.globalAlpha=alpha;if(filtro)X.filter=filtro;
  const k=Math.max(W/im.width,H/im.height)*(1.15+(t%20)*.012);X.drawImage(im,W/2-im.width*k/2,H*yc-im.height*k/2,im.width*k,im.height*k);X.restore();
  const g=X.createLinearGradient(0,0,0,H);g.addColorStop(0,'rgba(12,16,19,.88)');g.addColorStop(.45,'rgba(12,16,19,.3)');g.addColorStop(1,'rgba(12,16,19,.94)');X.fillStyle=g;X.fillRect(0,0,W,H);
}
function selo(q,texto='POLÊMICA',cor=K.ver,y=150){
  const s=back(q);X.save();X.translate(W/2,y);X.scale(s,s);X.font=`900 54px ${F}`;X.letterSpacing='4px';const w=X.measureText(texto).width+90;
  rr(-w/2,-46,w,92,46,cor);txt(texto,0,4,54,K.giz,{esp:4});X.restore();
}
function rodape(){txt('@resenhafc',W/2,H-70,34,'rgba(242,241,234,.6)',{peso:700,esp:2,borda:6});}
function carimbo(s,cx,cy,q,cor=K.am,size=150,ang=-.06){if(q<=0)return;const e=lerp(2.2,1,back(q));X.save();X.translate(cx,cy);X.rotate(ang);X.scale(e,e);X.globalAlpha=cl(q*2);txt(s,0,0,size,cor,{borda:18});X.restore();}
function circulo(im,x,y,r,q,borda=K.am,nome=''){
  if(q<=0)return;const s=back(q);X.save();X.translate(x,y);X.scale(s,s);
  X.beginPath();X.arc(0,0,r,0,7);X.fillStyle='#22282d';X.fill();
  if(im){X.save();X.beginPath();X.arc(0,0,r,0,7);X.clip();const k=Math.max(2*r/im.width,2*r/im.height)*1.05;X.drawImage(im,-im.width*k/2,-im.height*k/2+r*.1,im.width*k,im.height*k);X.restore();}
  else if(nome){txt(nome==='CR7'?'7':nome[0],0,r*.08,r*1.1,'rgba(242,241,234,.85)');}
  X.beginPath();X.arc(0,0,r,0,7);X.lineWidth=10;X.strokeStyle=borda;X.stroke();X.restore();
  if(nome)txt(nome,x,y+r*s+52,58,K.giz,{borda:12});
}
function bandeira(tipo,x,y,r){
  X.save();X.beginPath();X.arc(x,y,r,0,7);X.clip();
  if(tipo==='POR'){X.fillStyle='#046A38';X.fillRect(x-r,y-r,r*.8,2*r);X.fillStyle='#DA291C';X.fillRect(x-r+r*.8,y-r,2*r,2*r);X.beginPath();X.arc(x-r+r*.8,y,r*.38,0,7);X.fillStyle='#FFE900';X.fill();X.beginPath();X.arc(x-r+r*.8,y,r*.22,0,7);X.fillStyle='#DA291C';X.fill();}
  if(tipo==='DEN'){X.fillStyle='#C8102E';X.fillRect(x-r,y-r,2*r,2*r);X.fillStyle='#fff';X.fillRect(x-r*.45,y-r,r*.3,2*r);X.fillRect(x-r,y-r*.15,2*r,r*.3);}
  if(tipo==='BRA'){X.fillStyle='#009C3B';X.fillRect(x-r,y-r,2*r,2*r);X.beginPath();X.moveTo(x,y-r*.7);X.lineTo(x+r*.9,y);X.lineTo(x,y+r*.7);X.lineTo(x-r*.9,y);X.closePath();X.fillStyle='#FFDF00';X.fill();X.beginPath();X.arc(x,y,r*.33,0,7);X.fillStyle='#002776';X.fill();}
  if(tipo==='SGP'){X.fillStyle='#EF3340';X.fillRect(x-r,y-r,2*r,r);X.fillStyle='#fff';X.fillRect(x-r,y,2*r,r);}
  if(tipo==='JPN'){X.fillStyle='#fff';X.fillRect(x-r,y-r,2*r,2*r);X.beginPath();X.arc(x,y,r*.45,0,7);X.fillStyle='#BC002D';X.fill();}
  if(tipo==='ARG'){X.fillStyle='#74ACDF';X.fillRect(x-r,y-r,2*r,2*r);X.fillStyle='#fff';X.fillRect(x-r,y-r/3,2*r,2*r/3);X.beginPath();X.arc(x,y,r*.16,0,7);X.fillStyle='#F6B40E';X.fill();}
  X.restore();X.beginPath();X.arc(x,y,r,0,7);X.lineWidth=6;X.strokeStyle='rgba(242,241,234,.8)';X.stroke();
}
function placar(cx,cy,esc,a,b,ga,gb,treme=0,t=0){
  X.save();X.translate(cx+(treme?Math.sin(t*90)*treme:0),cy+(treme?Math.cos(t*77)*treme:0));X.scale(esc,esc);
  rr(-430,-130,860,260,40,'rgba(12,16,19,.7)');X.lineWidth=6;X.strokeStyle='rgba(242,241,234,.35)';X.beginPath();X.roundRect(-430,-130,860,260,40);X.stroke();
  bandeira(a,-330,-10,62);bandeira(b,330,-10,62);txt(a,-330,95,40,K.giz,{peso:800});txt(b,330,95,40,K.giz,{peso:800});
  txt(String(ga),-120,8,190,K.giz,{borda:14});txt('x',0,8,90,'rgba(242,241,234,.6)');txt(String(gb),120,8,190,K.giz,{borda:14});X.restore();
}
function cartao(cx,cy,ang,esc,cor=K.ver){X.save();X.translate(cx,cy);X.rotate(ang);X.scale(esc,esc);X.shadowColor='rgba(0,0,0,.5)';X.shadowBlur=30;rr(-70,-100,140,200,14,cor);X.restore();}
// emoji/elemento "meme": gotas de suor, risada
function emoji(e,x,y,size,q,ang=0){if(q<=0)return;X.save();X.translate(x,y);X.rotate(ang);X.scale(back(q),back(q));X.font=`${size}px "Noto Color Emoji", sans-serif`;X.textAlign='center';X.textBaseline='middle';X.fillText(e,0,0);X.restore();}

// ---------- legenda palavra a palavra ----------
let BLOCOS=[];const LEG_X=490,LEG_MAX=860;
function montaBlocos(){
  BLOCOS=[];
  LEG.forEach(([txt,dest],i)=>{
    const a=VZ?VZ[i][0]:RR[i], b=VZ?VZ[i][1]:RR[i+1];
    const w=txt.split(' ');const gr=[];for(let k=0;k<w.length;k+=3)gr.push(w.slice(k,k+3));
    const pes=gr.map(g=>g.join(' ').length+4);const tot=pes.reduce((x,y)=>x+y,0);
    let t0=a;gr.forEach((g,k)=>{const d=(b-a)*pes[k]/tot;const fim=k==gr.length-1?Math.max(t0+d,RR[i+1]-.05):t0+d;
      // tempo de cada palavra dentro do bloco (proporcional às letras): a palavra falada acende na legenda
      const pw=g.map(x=>x.replace(/[^\wçãéíóúâêôõ]/gi,'').length+2),tw=pw.reduce((x,y)=>x+y,0);let ta=t0;const wt=pw.map(v=>{const o=[ta,ta+(fim-t0)*v/tw];ta=o[1];return o;});
      BLOCOS.push({a:t0,b:fim,w:g,dest,wt});t0+=d;});
  });
}
// legenda na zona segura do Shorts: acima da área do título/canal (≈y>1540) e longe dos botões da direita (≈x>930)
function legenda(t,y=1450){
  const b=BLOCOS.find(o=>t>=o.a&&t<o.b);if(!b)return;
  const q=back(p(t,b.a,b.a+.12));X.save();X.translate(LEG_X,y);X.scale(lerp(.85,1,q),lerp(.85,1,q));palavras(b,(window.EDIT&&EDIT.legTam)||88,t);X.restore();
}
function palavras(b,size,t){
  X.font=`900 ${size}px ${F}`;let esp=size*.28;const ws=b.w.map(w=>w.toUpperCase());let lar=ws.map(w=>X.measureText(w).width);
  let tot=lar.reduce((a,c)=>a+c,0)+esp*(ws.length-1);
  if(tot>LEG_MAX){size=size*LEG_MAX/tot;X.font=`900 ${size}px ${F}`;esp=size*.28;lar=ws.map(w=>X.measureText(w).width);tot=lar.reduce((a,c)=>a+c,0)+esp*(ws.length-1);}
  // faixa escura translúcida atrás: leitura garantida sobre qualquer fundo, mesmo no sol do celular
  const E=window.EDIT||{},cD=E.destaque||K.am,cA=E.ativa||K.am,tD=E.txtDestaque||K.noite;
  if(E.legenda!=='contorno')rr(-tot/2-34,-size*.74,tot+68,size*1.48,size*.4,E.faixaLeg||'rgba(10,13,16,.66)');
  let x=-tot/2;const lim=s=>s.toLowerCase().replace(/[^a-zçãéíóúâêôõº0-9]/g,'');
  ws.forEach((w,i)=>{const d=lim(b.w[i]).startsWith(lim(b.dest))&&lim(b.dest).length>2;
    if(d)x+=size*.1; // folga para a caixa da palavra-chave não encostar nas vizinhas
    if(d){X.save();X.translate(x+lar[i]/2,0);X.rotate(-.025);X.shadowColor='rgba(0,0,0,.45)';X.shadowBlur=18;rr(-lar[i]/2-size*.16,-size*.62,lar[i]+size*.32,size*1.22,size*.2,cD);X.restore();
      txt(w,x+lar[i]/2,size*.03,size,tD);}
    else{ // palavra falada agora: acende em amarelo com um pulo curto; as outras ficam brancas
      const wt=b.wt&&b.wt[i],ativa=wt&&t!==undefined&&t>=wt[0]&&t<wt[1],pulo=ativa?1+.14*(1-ease(p(t,wt[0],wt[0]+.14))):1;
      X.save();X.translate(x+lar[i]/2,0);X.scale(pulo,pulo);txt(w,0,0,size,ativa?cA:K.giz,{borda:size*(E.legenda==='contorno'?.28:.2)});X.restore();}
    x+=lar[i]+esp+(d?size*.1:0);});
}
// ---------- v3: elementos extras para as cenas ----------
// tarja de nome (lower third) que entra pela esquerda
function faixaNome(nome,sub,y,q,cor=K.ver){
  if(q<=0)return;const e=ease(q),x=lerp(-900,70,e);X.save();X.globalAlpha=cl(q*3);
  X.font=`900 74px ${F}`;const w=Math.max(X.measureText(nome).width+90,sub?(X.font=`800 40px ${F}`,X.measureText(sub).width+90):0);
  rr(x,y-62,w,124,18,'rgba(12,16,19,.88)');rr(x,y-62,16,124,8,cor);
  txt(nome,x+48,y-(sub?14:0),74,K.giz,{al:'left'});if(sub)txt(sub,x+48,y+40,36,K.am,{al:'left',peso:800,esp:2});X.restore();
}
// relógio do minuto do lance ("8'")
function relogio(min,x,y,q,cor=K.ver){
  if(q<=0)return;const s=back(q);X.save();X.translate(x,y);X.scale(s,s);
  X.beginPath();X.arc(0,0,92,0,7);X.fillStyle='rgba(12,16,19,.9)';X.fill();X.lineWidth=12;X.strokeStyle='rgba(242,241,234,.25)';X.stroke();
  X.beginPath();X.arc(0,0,92,-Math.PI/2,-Math.PI/2+2*Math.PI*cl(q*1.4)*Math.min(1,parseInt(min)/90+.08));X.strokeStyle=cor;X.stroke();
  txt(min+"'",0,4,74,K.giz);X.restore();
}
// citação entre aspas
function aspas(texto,autor,y,q,cor=K.am){
  if(q<=0)return;X.save();X.globalAlpha=cl(q*2);const yy=lerp(y+30,y,ease(q));
  txt('“',150,yy-70,220,cor,{peso:900});
  const linhas=Array.isArray(texto)?texto:[texto];linhas.forEach((l,k)=>txt(l,W/2,yy+k*96,82,K.giz,{borda:12}));
  if(autor)txt('— '+autor,W/2,yy+linhas.length*96+20,42,cor,{peso:800,esp:2,borda:8});X.restore();
}
const contar=(n,q)=>Math.round(n*ease(q));
// ---------- v3: transições entre cenas ----------
const TR=.34; // duração da transição (s), centrada na troca de cena
const OFF=document.createElement('canvas');OFF.width=W;OFF.height=H;const OX=OFF.getContext('2d');
function acento(k){return (typeof ACENTO!=='undefined'&&ACENTO[k])||[K.ver,K.azul,K.fla,K.verdao][k%4];}
function estiloTrans(k){if(typeof TRANS!=='undefined'&&TRANS[k-1])return TRANS[k-1];return ['faixa','flash','faixa','glitch'][(k-1)%4];}
function para(x0,x1,s,cor){X.beginPath();X.moveTo(x0,0);X.lineTo(x1,0);X.lineTo(x1-s,H);X.lineTo(x0-s,H);X.closePath();X.fillStyle=cor;X.fill();}
function faixa(q,cor,dir){ // faixa diagonal que atravessa a tela; em q=.5 cobre tudo (a troca acontece por baixo)
  const e=q<.5?2*q*q:1-2*(1-q)*(1-q),s=W*.32,wid=W*1.5,lead=-W*.08+e*W*2.98;
  X.save();if(dir<0){X.translate(W,0);X.scale(-1,1);}
  para(lead+W*.03,lead+W*.13,s,K.am);para(lead-wid,lead,s,cor);para(lead-wid-W*.07,lead-wid,s,K.noite);
  X.restore();
}
function flash(q){
  const a=q<.5?q*2:2-2*q;if(a<=0)return;X.save();X.globalAlpha=a*.9;
  const g=X.createRadialGradient(W/2,H*.45,0,W/2,H*.45,H*.8);g.addColorStop(0,'rgba(255,250,235,1)');g.addColorStop(.45,'rgba(255,210,31,.6)');g.addColorStop(1,'rgba(255,210,31,0)');
  X.fillStyle=g;X.fillRect(0,0,W,H);X.restore();
}
function glitch(q,k){
  const a=q<.5?q*2:2-2*q;if(a<=.02)return;OX.clearRect(0,0,W,H);OX.drawImage(C,0,0);X.clearRect(0,0,W,H);
  let y=0,j=0;while(y<H){const h=36+((k*97+j*131+Math.floor(q*6)*17)%7)*34;const dx=(((k*53+j*71+Math.floor(q*6)*29)%11)-5)*a*30;
    X.drawImage(OFF,0,y,W,h,dx,y,W,h);y+=h;j++;}
  X.save();X.globalAlpha=.35*a;X.globalCompositeOperation='lighter';X.drawImage(OFF,10*a,0);X.restore();
  X.save();X.globalAlpha=.55*a;for(let b=0;b<5;b++){const yy=((k*211+b*389+Math.floor(q*8)*97)%H);X.fillStyle=b%2?K.am:acento(k);X.fillRect(0,yy,W,8+b*3);}X.restore();
}
function tremor(t){
  let x=0,y=0;if(typeof IMP==='undefined')return [0,0];
  for(const t0 of IMP){const d=t-t0;if(d>=0&&d<.32){const a=18*Math.pow(1-d/.32,2);x+=a*Math.sin(d*95);y+=a*Math.cos(d*81);}}return [x,y];
}
// grão de filme (3 texturas fixas, alternadas por quadro) e vinheta
const GR=[0,1,2].map(s=>{const c=document.createElement('canvas');c.width=c.height=256;const g=c.getContext('2d');const d=g.createImageData(256,256);
  let r=1234567+s*7919;for(let i=0;i<d.data.length;i+=4){r=(r*1103515245+12345)&0x7fffffff;const v=r%256;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=255;}g.putImageData(d,0,0);return c;});
function acabamento(t){
  X.save();X.globalAlpha=.055;X.globalCompositeOperation='soft-light';X.fillStyle=X.createPattern(GR[Math.floor(t*30)%3],'repeat');X.fillRect(0,0,W,H);X.restore();
  if(!temVideo()){const v=X.createRadialGradient(W/2,H/2,H*.32,W/2,H/2,H*.72);v.addColorStop(0,'rgba(0,0,0,0)');v.addColorStop(1,'rgba(0,0,0,.42)');X.fillStyle=v;X.fillRect(0,0,W,H);}
}
function progresso(t){X.fillStyle='rgba(242,241,234,.18)';X.fillRect(0,0,W,10);X.fillStyle=K.am;X.fillRect(0,0,W*cl(t/window.DUR),10);}
// ---------- laço ----------
window.draw=function(t){
  const n=CENAS.length;let i=0;while(i<n-1&&t>=RR[i+1])i++;SEG=i;
  const l=t-RR[i],u=cl(l/(RR[i+1]-RR[i]));
  const pin=window.PUNCH===false?0:.07*(1-ease(cl(l/.35))),sh=tremor(t),tem=sh[0]||sh[1];
  const esc=1+pin+(tem?.035:0);
  X.save();X.clearRect(0,0,W,H);X.translate(W/2+sh[0],H/2+sh[1]);X.scale(esc,esc);X.translate(-W/2,-H/2);CENAS[i](t,l,u);X.restore();
  if(!(window.SEM_LEGENDA_FINAL&&i===n-1))legenda(t,window.LEG_Y?LEG_Y(i):1450);
  acabamento(t);
  for(let k=1;k<n;k++){const q=(t-(RR[k]-TR/2))/TR;if(q<0||q>1)continue;const e=estiloTrans(k);
    if(e==='faixa')faixa(q,acento(k),k%2?1:-1);else if(e==='flash')flash(q);else if(e==='glitch')glitch(q,k);}
  progresso(t);
};
window.frames=function(t0,n,fps,fmt){const out=[];for(let i=0;i<n;i++){draw(t0+i/fps);out.push(C.toDataURL(fmt||'image/jpeg',.93));}return out;};
const IMG={};
function iniciar(){
  window.DUR=RR[RR.length-1];montaBlocos();
  const carrega=n=>new Promise(r=>{const i=new Image();i.onload=()=>{IMG[n]=i;r()};i.onerror=()=>r();i.src='fotos/'+n+'.jpg';});
  Promise.all([document.fonts.ready,...FOTOS.map(carrega)]).then(()=>{draw(0);window.PRONTO=true;});
}
