{
const $=i=>document.getElementById(i),CH='orto_prova_visita_v1',calmo=matchMedia('(prefers-reduced-motion:reduce)').matches;
const nuovo=()=>({spore:10,risp:0,visita:0,attesa:null,inv:{viola:0,brace:0,occhio:0},semi:{brace:0,occhio:0},vasi:[{p:'viola',g:1,a:1,f:0},{p:'viola',g:.55,a:.25,f:0},null],migl:{lampada:0,acqua:0,terra:0},aiuto:1});
const valido=x=>x&&typeof x.spore=='number'&&Array.isArray(x.vasi)&&x.vasi.length==3&&x.inv&&x.semi&&x.migl;
let S=nuovo(),modo='casa',sel=0,scena=null,conto=6,suono=false,ac=null,scritto=null,faccia='neutro',lett=0;
const salva=()=>{try{localStorage.setItem(CH,JSON.stringify(S))}catch(e){}};
const img=(n,c='')=>`<img src="img/${n}.webp" alt="" class="${c}" draggable="false">`;
const NOMI={spore:'Spore',s_brace:'seme di Brace Lenta',s_occhio:'seme di Occhio Pigro'},ICO=k=>k=='spore'?'spora':k[1]=='_'?'seme':'fiore-'+k;
const grado=()=>GRADI.reduce((a,g,i)=>S.risp>=g[0]?i:a,0);
/* suoni, spenti all'inizio */
function nota(f,d=.1,t='triangle',v=.09,r=0){if(!suono||!ac)return;const o=ac.createOscillator(),g=ac.createGain(),n=ac.currentTime+r;o.type=t;o.frequency.setValueAtTime(f,n);o.frequency.exponentialRampToValueAtTime(f*.7,n+d);g.gain.setValueAtTime(v,n);g.gain.exponentialRampToValueAtTime(.001,n+d);o.connect(g).connect(ac.destination);o.start(n);o.stop(n+d)}
const SU={toc(){nota(150,.09,'square',.1);nota(140,.09,'square',.1,.19)},acqua(){nota(620,.12,'sine');nota(480,.14,'sine',.07,.09)},ok(){nota(330,.1);nota(495,.16,'triangle',.09,.1)},no(){nota(170,.25,'sawtooth',.05)},voce(){nota(95+Math.random()*30,.05,'triangle',.06)}};
/* facce */
$('facce').innerHTML=['zorbo','zorbo-chiusi','zorbo-parla','zorbo-contento','zorbo-duro'].map(n=>img(n)).join('');
const F=$('facce').children,FI={neutro:0,chiusi:1,parla:2,contento:3,duro:4};
const mostra=n=>{for(let i=0;i<5;i++)F[i].classList.toggle('on',i==FI[n])};
const posa=n=>{faccia=n||'neutro';mostra(faccia)};
mostra('neutro');
(function batti(){setTimeout(()=>{if(scena&&!scritto&&faccia!='contento'){mostra('chiusi');setTimeout(()=>{if(!scritto)mostra(faccia)},150)}batti()},2600+Math.random()*3200)})();
function di(t,f,poi){
 clearInterval(scritto);posa(f);const d=$('detto');$('nube').classList.add('on');$('mondo').classList.remove('tocca');
 const fine=()=>{clearInterval(scritto);scritto=null;d.textContent=t;mostra(faccia);finisci=null;$('mondo').classList.add('tocca');poi&&poi()};
 if(calmo){fine();return}
 d.innerHTML='<span></span><span style="opacity:0"></span>';let i=0;finisci=fine;
 scritto=setInterval(()=>{i+=2;d.firstChild.textContent=t.slice(0,i);d.lastChild.textContent=t.slice(i);if(i%6==0){mostra((i/6)%2?'parla':faccia);SU.voce()}if(i>=t.length)fine()},36);
}
let finisci=null,tAvv,dopo='';
function avviso(t){const a=$('avviso');a.textContent=t;a.classList.toggle('giu',!!scena);a.classList.add('on');clearTimeout(tAvv);tAvv=setTimeout(()=>a.classList.remove('on'),2600)}
function vola(i,nomi){nomi.forEach((n,k)=>{const e=document.createElement('img');e.src='img/'+n+'.webp';e.className='vola';e.style.cssText=`left:${[16.8,50,83.2][i]}%;bottom:26%;--x:${(k-(nomi.length-1)/2)*46}px;animation-delay:${k*.08}s`;$('mondo').append(e);setTimeout(()=>e.remove(),calmo?700:1100)})}
/* visite */
const ordine=()=>S.visita<VISITE.length?VISITE[S.visita]:GIRI[(S.visita-VISITE.length)%GIRI.length];
const manca=v=>Object.entries(v).filter(([k,n])=>S.inv[k]<n).map(([k,n])=>`${n-S.inv[k]} × ${PIANTE[k].n}`);
const bussa=()=>$('mondo').classList.contains('bussa');
function chiama(){$('mondo').classList.add('bussa');SU.toc();if(modo=='casa')fronte()}
function apri(){
 if(scena)return;
 if(!bussa()){avviso(S.attesa?'Zorbo torna quando hai quello che gli serve.':'Nessuno. Solo corridoio.');return}
 $('mondo').classList.remove('bussa');$('mondo').classList.add('dentro');
 scena={o:ordine(),n:0,r:0,fase:'parla',passo:0,paz:grado()>=2?3:2,riso:0,chiusa:0};modo='visita';posa('neutro');disegna();$('fronte').innerHTML='';
 setTimeout(()=>{if(S.attesa){scena.fase='baratto';di('Rieccomi. Il naso mi dice che ora ce l\'hai.','neutro',fronte)}else battuta()},calmo?0:850);
}
function battuta(){const p=scena.o.parla[scena.n];if(!p){scena.fase='baratto';fronte();return}scena.fase='attendi';fronte();di(p.t,p.f,()=>{scena.fase='parla';if(!p.s&&scena.n==scena.o.parla.length-1){scena.n++;scena.fase='baratto'}fronte()})}
function scegli(i){const c=scena.o.parla[scena.n].s[i];scena.r+=c.r;scena.n++;scena.fase='attendi';fronte();if(c.r)segno(c.r);di(c.d,c.f,()=>{scena.fase='avanti';fronte()})}
function segno(r){avviso(r>0?'Zorbo se lo ricorderà. Rispetto +'+r:'L\'ha presa male. Rispetto '+r)}
const offerta=()=>{const o={...scena.o.offre};if(!scena.chiusa){o.spore=(o.spore||0)+scena.passo*7;if(scena.passo>=3)o.s_brace=(o.s_brace||0)+1}return o};
function tratta(k){
 const T=TRATTA[k];if(scena.chiusa||scena.passo>=3&&k!='ridi')return;
 if(k=='ridi'){scena.riso=1;scena.paz++;scena.fase='attendi';fronte();di(T.d[0],'contento',torna);return}
 scena.paz-=T.k;scena.fase='attendi';
 if(scena.paz<0){scena.chiusa=1;scena.r-=1;SU.no();fronte();di(ROTTA,'duro',torna);segno(-1);return}
 scena.passo=Math.min(3,scena.passo+T.p);fronte();di(T.d[Math.min(2,scena.passo-1)],scena.paz==0?'duro':'neutro',torna)
}
const torna=()=>{scena.fase='baratto';fronte()};
function affare(){
 const v=scena.o.vuole,o=offerta();if(manca(v).length)return;
 for(const k in v)S.inv[k]-=v[k];
 for(const k in o)if(k=='spore')S.spore+=o[k];else S.semi[k.slice(2)]+=o[k];
 scena.r+=2;SU.ok();vola(1,Object.keys(o).map(ICO));
 const g0=grado();S.risp=Math.max(0,S.risp+scena.r);S.visita++;S.attesa=null;const g1=grado();salva();testata();
 scena.fase='attendi';scena.g=g1>g0?g1:0;scena.fatto=1;fronte();di(scena.o.poi,'contento',()=>{scena.fase='premio';fronte()});
}
const DONI={1:['Un\'ultima cosa. Quella O spenta mi dà fastidio da quando sono entrato. Appena esco, guarda su.','Zorbo ha riparato il neon ORTO.'],2:['Tieni, un vaso. Era di uno che non torna. Tranquillo: ha solo traslocato.','Hai un terzo vaso sul bancone.'],3:['Da oggi non busso. Cioè, busso. Ma per educazione.','Zorbo è di casa: ti lascia 2 semi di Occhio Pigro.']};
function premio(){
 if(!scena.g){esce();return}
 const [t,a]=DONI[scena.g];if(scena.g==2&&!S.vasi[2])S.vasi[2]={p:null};if(scena.g==3)S.semi.occhio+=2;scena.g=0;scena.fase='attendi';fronte();salva();testata();disegna();if(S.risp>=GRADI[2][0])avviso(a);else dopo=a;SU.ok();
 di(t,'contento',()=>{scena.fase='premio';fronte()});
}
function rinvia(){S.attesa=1;if(scena.r){S.risp=Math.max(0,S.risp+scena.r);testata()}salva();esce()}
function esce(){const f=scena.fatto&&scena.o.fine;clearInterval(scritto);scritto=null;scena=null;$('nube').classList.remove('on');$('mondo').classList.remove('dentro','tocca');modo=f?'fine':'casa';conto=f?30:14;testata();disegna();fronte();if(dopo){const a=dopo;dopo='';setTimeout(()=>{avviso(a);SU.ok()},700)}}
/* piante */
function vaso(i){
 const v=S.vasi[i];sel=i;
 if(!v){avviso('Il terzo vaso arriva quando Zorbo ti ritiene affidabile.');return}
 if(!v.p){modo=scena?modo:'semi';if(scena)avviso('Prima finisci con Zorbo.');else fronte();return}
 if(v.g>=1){const n=2+(v.f==2?1:0)+S.migl.terra;S.inv[v.p]+=n;S.spore+=PIANTE[v.p].sp;vola(i,[...Array(n).fill('fiore-'+v.p),'spora']);avviso(`${n} fiori di ${PIANTE[v.p].n} e ${PIANTE[v.p].sp} Spore`);SU.ok();S.vasi[i]={p:null};S.aiuto=Math.max(S.aiuto,2);if(!scena&&modo!='semi')modo='casa'}
 else if(v.f==1){v.f=2;vola(i,['foglia-secca']);avviso('Foglia secca tolta: un fiore in più al raccolto');SU.ok()}
 else if(v.a<.75){v.a=1;vola(i,['goccia','goccia']);SU.acqua()}
 else avviso(`${PIANTE[v.p].n}: ${Math.ceil((1-v.g)*PIANTE[v.p].tempo/vel())} secondi. Non ha sete.`);
 salva();testata();disegna();fronte();
}
function pianta(p){const v=S.vasi[sel];if(!v||v.p)return;if(p!='viola'){if(!S.semi[p])return;S.semi[p]--}S.vasi[sel]={p,g:0,a:.6,f:0};modo='casa';SU.acqua();salva();disegna();fronte()}
const vel=()=>1+S.migl.lampada*.35;
function disegna(){
 S.vasi.forEach((v,i)=>{const e=$('v'+i),k=v?v.p||'vuoto':'no';
  if(e.dataset.k!=k){e.dataset.k=k;e.innerHTML=k=='no'?'<span class="posto">Vaso<br>in arrivo</span>':img('vaso')+(v.p?`<span class="dond">${img('pianta-foglie','fg')}${img(PIANTE[v.p].img,'fi')}</span>`:'')+'<span class="s"></span><span class="barra"><i></i></span>'}
  if(!v){e.className='vaso';e.setAttribute('aria-label','Posto per il terzo vaso');return}
  const pr=v.p&&v.g>=1,st=v.p&&!pr&&v.a<=.3,fo=v.p&&!pr&&v.f==1;
  e.className='vaso'+(pr?' pronta':'')+(st?' sete':'')+(pr||st||fo||!v.p&&!scena?' vivo':'');
  e.setAttribute('aria-label',v.p?`${PIANTE[v.p].n}, ${pr?'pronta da raccogliere':fo?'foglia secca da togliere':st?'ha sete':'cresce, '+Math.floor(v.g*100)+'%'}`:'Vaso vuoto, pianta un seme');
  const s=pr?'':fo?'foglia-secca':st?'goccia':!v.p&&!scena?'seme':'',se=e.querySelector('.s');if(se.dataset.s!=s){se.dataset.s=s;se.innerHTML=s?img(s,'segno'):''}
  e.querySelector('.barra').style.visibility=v.p?'':'hidden';
  if(v.p){const a=e.querySelector('.fg'),b=e.querySelector('.fi'),g=v.g;a.style.transform=`scale(${.2+Math.min(1,g/.6)*.8})`;const h=Math.max(0,Math.min(1,(g-.5)/.5));b.style.opacity=h>0?1:0;b.style.transform=`scale(${.62+h*.38})`;a.style.opacity=h>.9?0:1;e.querySelector('i').style.width=(st?v.a:g)*100+'%'}
 });
}
/* testata e fronte del bancone */
function testata(){
 $('spore').textContent=S.spore;const g=grado(),a=GRADI[g][0],b=GRADI[g+1];$('grado').textContent='Rispetto di Zorbo: '+GRADI[g][1];$('ri').style.width=(b?(S.risp-a)/(b[0]-a)*100:100)+'%';
 if(!scena)$('mondo').classList.toggle('riparato',g>=1);
 $('suono').setAttribute('aria-pressed',suono);$('suono').innerHTML=`<svg viewBox="0 0 24 24" fill="none" stroke="${suono?'#b6f04a':'#cdbfa8'}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M4 9v6h4l5 4V5L8 9Z" fill="${suono?'#b6f04a':'#cdbfa8'}"/>${suono?'<path d="M16.5 9q2 3 0 6M19.5 6.500q4 5.500 0 11"/>':'<path d="M17 9.500l5 5M22 9.500l-5 5"/>'}</svg>`;
}
const b=(a,t,c='',x='')=>`<button class="b ${c}" data-a="${a}" ${x}>${t}</button>`;
const roba=(o,mio)=>'<div class="roba">'+Object.entries(o).map(([k,n])=>`<span class="${mio&&S.inv[k]<n?'no':''}" title="${NOMI[k]||PIANTE[k].n}">${img(ICO(k))}${mio?`${Math.min(S.inv[k],n)} di ${n}`:'× '+n}</span>`).join('')+'</div>';
const elenco=o=>Object.entries(o).map(([k,n])=>`${n} ${k=='spore'?'Spore':k[1]=='_'?(n>1?'semi':'seme')+' di '+PIANTE[k.slice(2)].n:PIANTE[k].n}`).join(', ');
function consiglio(){
 if(bussa())return '<b>Bussano.</b> Tocca la porta per aprire.';
 const v=S.vasi.filter(Boolean);
 if(v.some(x=>x.p&&x.g>=1))return 'Il bordo arancio dice cosa puoi toccare. <b>Una pianta è pronta:</b> toccala per raccogliere.';
 if(v.some(x=>x.p&&x.f==1))return '<b>Una foglia si è seccata.</b> Toglila e avrai un fiore in più.';
 if(v.some(x=>x.p&&x.a<=.3))return '<b>Una pianta ha sete</b> e ha smesso di crescere. Toccala per bagnarla.';
 if(v.some(x=>!x.p))return '<b>Hai un vaso vuoto.</b> Toccalo e scegli un seme.';
 if(S.attesa)return `Zorbo aspetta: <b>${manca(ordine().vuole).join(', ')||'hai tutto, sta tornando'}</b>`;
 return 'Le piante crescono. Tutto tranquillo, per ora.';
}
function fronte(){
 const e=$('fronte');let h='';$('mensola').classList.toggle('vivo',modo=='casa'&&S.vasi.some(v=>v&&!v.p));$('porta').classList.toggle('vivo',bussa());
 if(modo=='casa')h=`<p id="cons">${consiglio()}</p><div class="file tre">${b('frigo',img('fiore-viola')+'Scorta','ico')}${b('semi',img('seme')+'Semi','ico')}${b('banco',img('goccia')+'Attrezzi','ico')}</div>${bussa()?`<div class="file" style="margin-top:0">${b('apri','Apri la porta','f')}</div>`:''}`;
 else if(modo=='frigo')h=`<p>${Object.keys(PIANTE).map(k=>`${PIANTE[k].n}: <b>${S.inv[k]}</b>`).join(' &nbsp; ')}<br>${S.attesa?'Zorbo ti ha chiesto <b>'+elenco(ordine().vuole)+'</b>.':'Il frigo respira piano. Per ora nessuna richiesta.'}</p><div class="file">${b('casa','Chiudi il frigo')}</div>`;
 else if(modo=='semi'){const libero=S.vasi.findIndex(v=>v&&!v.p);if(!(S.vasi[sel]&&!S.vasi[sel].p))sel=libero;
  h=`<p>${libero<0?'I vasi sono tutti occupati. Ecco i semi che hai.':'Cosa pianti nel vaso '+['a sinistra','al centro','a destra'][sel]+'?'}</p><div class="file tre">${Object.keys(PIANTE).map(k=>{const n=k=='viola'?1:S.semi[k];return b('pianta',`${PIANTE[k].n}<small>${k=='viola'?'sempre':n?'× '+n:'dal baratto'}, ${Math.round(PIANTE[k].tempo/vel())} s</small>`,'v',`data-k="${k}" ${n&&libero>=0?'':'disabled'}`)}).join('')}</div><div class="file" style="margin-top:0">${b('casa','Indietro')}</div>`}
 else if(modo=='banco')h=`<p>Con le Spore migliori la tana. Ne hai <b>${S.spore}</b>.</p><div class="file tre">${[['acqua','Vasi col fondo','sete più lenta',25],['lampada','Lampada viola','crescita +35%',45],['terra','Terra grassa','un fiore in più',80]].map(([k,t,d,c])=>b('migliora',`${t}<small>${S.migl[k]?'fatto':d+', '+c+' Spore'}</small>`,S.migl[k]?'':'v',`data-k="${k}" data-c="${c}" ${S.migl[k]||S.spore<c?'disabled':''}`)).join('')}</div><div class="file" style="margin-top:0">${b('casa','Indietro')}</div>`;
 else if(modo=='fine')h=`<p><b>La storia di prova finisce qui.</b> La prossima a bussare sarà Nonna Nebula, quando sarà disegnata. Puoi continuare: Zorbo torna con altri scambi.</p><div class="file due">${b('casa','Continua','v')}${b('daccapo','Ricomincia da zero')}</div>`;
 else if(modo=='visita'&&scena){const s=scena;
  if(s.fase=='attendi')h=`<div class="file">${b('salta','Salta','','style="opacity:.75"')}</div>`;
  else if(s.fase=='parla')h=`<div class="file">${s.o.parla[s.n].s.map((c,i)=>b('scegli',c.t,'scelta',`data-i="${i}"`)).join('')}</div>`;
  else if(s.fase=='avanti')h=`<div class="file">${b('avanti',s.n<s.o.parla.length?'Continua':'Parliamo dello scambio','f')}</div>`;
  else if(s.fase=='premio')h=`<div class="file">${b('premio',s.g?'Aspetta, che fai?':'Alla prossima','f')}</div>`;
  else if(s.fase=='baratto'){const m=manca(s.o.vuole),fin=s.chiusa||s.passo>=3;
   h=`<div class="scambio"><div><h3>Tu dai</h3>${roba(s.o.vuole,1)}</div><svg viewBox="0 0 30 40" fill="none" stroke="#f08a3c" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"><path d="M4 13H25L18 6M26 27H5L12 34"/></svg><div><h3>Zorbo dà</h3>${roba(offerta())}</div></div>
   ${fin?'':`<div class="file ${s.riso?'due':'tre'}" style="margin-top:0">${['calma','duro','ridi'].filter(k=>k!='ridi'||!s.riso).map(k=>b('tratta',`${TRATTA[k].t}<small>${TRATTA[k].e}</small>`,'',`data-k="${k}"`)).join('')}</div>`}
   <div class="file due">${b('rinvia',m.length?'Torna quando ce l\'ho':'Non ora')}${b('affare',m.length?`Ti mancano<small>${m.join(', ')}</small>`:'Affare fatto','v',m.length?'disabled':'')}</div>`}}
 if(e.dataset.h!=h){e.dataset.h=h;const a=document.activeElement,k=a&&e.contains(a)&&a.dataset.a;e.innerHTML=h;if(k){const n=e.querySelector(`[data-a="${k}"]:not(:disabled)`)||e.querySelector('.b:not(:disabled)');n&&n.focus({preventScroll:true})}}
}
const AZ={apri,frigo(){if(!scena){modo=modo=='frigo'?'casa':'frigo';fronte()}},semi(){if(!scena){modo='semi';fronte()}},banco(){modo='banco';fronte()},casa(){modo='casa';fronte()},vaso(d){vaso(+d.i)},pianta(d){pianta(d.k)},
 migliora(d){if(S.spore<+d.c||S.migl[d.k])return;S.spore-=+d.c;S.migl[d.k]=1;SU.ok();salva();testata();fronte()},scegli(d){scegli(+d.i)},avanti(){battuta()},premio,affare,rinvia,tratta(d){tratta(d.k)},salta(){finisci&&finisci()},
 daccapo(){S=nuovo();salva();conto=6;modo='casa';testata();disegna();fronte()},suono(){suono=!suono;if(suono){try{ac=ac||new(window.AudioContext||webkitAudioContext)();ac.resume()}catch(e){suono=false}SU.ok()}testata()}};
document.addEventListener('click',ev=>{const t=ev.target.closest('[data-a]');if(t&&!t.disabled)AZ[t.dataset.a](t.dataset);else if(finisci&&ev.target.closest('#scena'))finisci()});
/* tempo: solo a pagina visibile */
let ult=performance.now();
function passo(dt){
 S.vasi.forEach(v=>{if(!v||!v.p||v.g>=1)return;const t=PIANTE[v.p].tempo;v.a=Math.max(0,v.a-dt/(S.migl.acqua?60:30));if(v.a>0)v.g=Math.min(1,v.g+dt*vel()/t);if(v.f==0&&v.g>.42)v.f=v.p=='viola'&&S.visita==0?0:1;if(v.f==1&&v.g>=1)v.f=0});
 if(!scena&&!bussa()){if(!S.attesa)conto-=dt;else if(!manca(ordine().vuole).length)conto=Math.min(conto,3)-dt;if(conto<=0){conto=14;chiama()}}
}
setInterval(()=>{const n=performance.now(),dt=Math.min(1,(n-ult)/1000);ult=n;if(document.hidden)return;passo(dt);disegna();if(modo=='casa'){fronte()}else if(scena&&scena.fase=='baratto')fronte();else $('porta').classList.toggle('vivo',bussa())},250);
setInterval(()=>{if(!document.hidden)salva();if(bussa()&&!document.hidden)SU.toc()},5200);
addEventListener('pagehide',salva);
function avvia(d){try{const x=valido(d)?d:JSON.parse(localStorage.getItem(CH));if(valido(x)){const n=nuovo();S={...n,...x,inv:{...n.inv,...x.inv},semi:{...n.semi,...x.semi},migl:{...n.migl,...x.migl}}}}catch(e){}testata();disegna();fronte()}
const hot=window.claude&&window.claude.hot;if(hot&&hot.snapshot)hot.snapshot(()=>S);hot&&hot.ready?hot.ready(avvia):avvia(hot&&hot.data);
window.__orto={get S(){return S},get scena(){return scena},get modo(){return modo},passo:s=>{for(let i=0;i<s*4;i++)passo(.25);disegna();fronte()}};
}
