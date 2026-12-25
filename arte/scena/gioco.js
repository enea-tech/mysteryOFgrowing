{
const $=i=>document.getElementById(i),CH='orto_prova_visita_v1',calmo=matchMedia('(prefers-reduced-motion:reduce)').matches;
const nuovo=()=>({spore:10,p:{zorbo:{r:0,v:0,a:0},nebula:{r:0,v:0,a:0},kaktus:{r:0,v:0,a:0,t:0}},ultimo:'',turno:0,guardia:0,invito:0,fine:0,inv:{viola:0,brace:0,occhio:0},pre:{viola:0,brace:0,occhio:0},brodi:{cometa:0,rugiada:0,stella:0},semi:{brace:0,occhio:0},vasi:[{p:'viola',g:1,a:1,f:0},{p:'viola',g:.55,a:.25,f:0},null],migl:{lampada:0,acqua:0,terra:0,nonna:0,porta:0,turni:0,tubi:0},aiuto:1});
const CHI=['zorbo','nebula','kaktus'],noto=c=>c=='zorbo'||S.p[c].v||S.p[c].a,durata=()=>S.migl.turni?60:40,min=s=>s>60?Math.ceil(s/60)+' minuti':'un minuto';
const valido=x=>x&&typeof x.spore=='number'&&Array.isArray(x.vasi)&&x.vasi.length==3&&x.inv&&x.semi&&x.migl;
let S=nuovo(),modo='casa',sel=0,scena=null,conto=6,suono=false,ac=null,scritto=null,faccia='neutro',lett=0;
const salva=()=>{try{localStorage.setItem(CH,JSON.stringify(S))}catch(e){}};
const img=(n,c='')=>`<img src="img/${n}.webp" alt="" class="${c}" draggable="false">`;
const ICO=k=>k=='spore'?'spora':k=='guardia'?k:k.startsWith('s_')?'seme':k.startsWith('b_')?'brodo-'+k.slice(2):'fiore-'+k;
const nome=(k,n=2)=>k=='spore'?'Spore':k.startsWith('s_')?(n>1?'semi':'seme')+' di '+PIANTE[k.slice(2)].n:k.startsWith('b_')?BRODI[k.slice(2)].n:PIANTE[k].n;
let mira='';const chi=()=>scena?scena.c:mira||S.ultimo||'zorbo',grado=(c=chi())=>GENTE[c].gradi.reduce((a,g,i)=>S.p[c].r>=g[0]?i:a,0);
/* suoni, spenti all'inizio */
function nota(f,d=.1,t='triangle',v=.09,r=0){if(!suono||!ac)return;const o=ac.createOscillator(),g=ac.createGain(),n=ac.currentTime+r;o.type=t;o.frequency.setValueAtTime(f,n);o.frequency.exponentialRampToValueAtTime(f*.7,n+d);g.gain.setValueAtTime(v,n);g.gain.exponentialRampToValueAtTime(.001,n+d);o.connect(g).connect(ac.destination);o.start(n);o.stop(n+d)}
const SU={toc(){nota(150,.09,'square',.1);nota(140,.09,'square',.1,.19)},acqua(){nota(620,.12,'sine');nota(480,.14,'sine',.07,.09)},ok(){nota(330,.1);nota(495,.16,'triangle',.09,.1)},no(){nota(170,.25,'sawtooth',.05)},voce(){nota(95+Math.random()*30,.05,'triangle',.06)}};
/* facce */
$('facce').innerHTML=CHI.flatMap(p=>['','-chiusi','-parla','-contento','-duro'].map(e=>img(p+e))).join('');
const F=$('facce').children,FI={neutro:0,chiusi:1,parla:2,contento:3,duro:4};
let base=0;const mostra=n=>{for(let i=0;i<F.length;i++)F[i].classList.toggle('on',i==base+FI[n])};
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
const ordine=c=>{const g=GENTE[c],v=S.p[c].v;return v<g.visite.length?g.visite[v]:g.giri[(v-g.visite.length)%g.giri.length]};
const ho=(k,o)=>o.pregio?S.pre[k]:S.inv[k];
const manca=o=>Object.entries(o.vuole).filter(([k,n])=>ho(k,o)<n).map(([k,n])=>`${n-ho(k,o)} × ${PIANTE[k].n}${o.pregio?' curata':''}`);
/* chi può venire: Nebula arriva dopo due visite di Zorbo, Kaktus quando Nebula lo ha annunciato; chi aspetta qualcosa torna solo quando ce l'hai */
const PUO={zorbo:()=>1,nebula:()=>S.p.zorbo.v>=2,kaktus:()=>S.invito||S.p.zorbo.v>=3&&S.p.nebula.v>=2||S.p.kaktus.v};
/* poi si alternano: passa chi manca da più tempo. Prima di tutti, chi aspetta una promessa pronta */
const prossimo=()=>{const l=CHI.filter(c=>PUO[c]()&&(!S.p[c].a||!manca(ordine(c)).length)),q=c=>(c==S.ultimo?1e6:0)+((S.p[c].t>0||c=='kaktus'&&S.invito&&!S.p[c].v)&&salta!=c?-2e6:0)+(S.p[c].u||0);return l.sort((a,b)=>q(a)-q(b))[0]};
let atteso='zorbo',salta='';
const bussa=()=>$('mondo').classList.contains('bussa');
function chiama(){atteso=prossimo();if(!atteso)return;$('mondo').classList.add('bussa');SU.toc();if(modo=='casa')fronte()}
function apri(){
 if(scena)return;
 if(!bussa()){avviso(CHI.some(c=>S.p[c].a)?'Nessuno. Tornano quando hai quello che serve.':'Nessuno. Solo corridoio.');return}
 $('mondo').classList.remove('bussa');$('mondo').classList.add('dentro');
 S.ultimo=atteso;mira='';if(salta!=atteso)salta='';S.p[atteso].u=++S.turno;base=CHI.indexOf(atteso)*5;$('nome').textContent=GENTE[atteso].n;scena={c:atteso,g:GENTE[atteso],o:ordine(atteso),n:0,r:0,fase:'parla',passo:0,paz:grado(atteso)>=2?3:2,una:0,chiusa:0,fatto:0,doni:[]};modo='visita';testata();posa('neutro');disegna();$('fronte').innerHTML='';
 setTimeout(()=>{const p=S.p[scena.c],g=scena.g;if(p.a){scena.fase='baratto';di(p.t>0?g.tenuta:p.t<0?g.tardi:g.torna,p.t>0?'contento':'neutro',fronte)}else battuta()},calmo?0:850);
}
function battuta(){const p=scena.o.parla[scena.n];if(!p){scena.fase='baratto';fronte();return}scena.fase='attendi';fronte();di(p.t,p.f,()=>{scena.fase='parla';if(!p.s&&scena.n==scena.o.parla.length-1){scena.n++;scena.fase='baratto'}fronte()})}
function scegli(i){const c=scena.o.parla[scena.n].s[i];scena.r+=c.r;scena.n++;scena.fase='attendi';fronte();if(c.r)segno(c.r);di(c.d,c.f,()=>{scena.fase='avanti';fronte()})}
function segno(r){avviso(r>0?scena.g.si+'. Rispetto +'+r:scena.g.no+'. Rispetto '+r)}
const offerta=()=>{const o={...scena.o.offre},piu=(x,q)=>{for(const k in x)o[k]=(o[k]||0)+x[k]*q};if(!scena.chiusa){piu(scena.g.passo,scena.passo);if(scena.passo>=3)piu(scena.g.colmo,1)}if(S.p[scena.c].t>0)piu(scena.g.parola,1);return o};
function tratta(k){
 const T=scena.g.tratta[k];if(scena.chiusa||scena.passo>=3||T.una&&scena.una)return;
 scena.fase='attendi';if(T.una)scena.una=1;scena.paz-=T.k;
 if(scena.paz<0){scena.chiusa=1;scena.r-=1;SU.no();fronte();segno(-1);di(scena.g.rotta,'duro',torna);return}
 if(T.r){scena.r+=T.r;segno(T.r)}
 scena.passo=Math.min(3,scena.passo+T.p);fronte();di(T.d[T.p?Math.min(2,scena.passo-1):0],T.f||(scena.paz==0?'duro':'neutro'),torna)
}
const torna=()=>{scena.fase='baratto';fronte()};
function affare(){
 const q=scena.o,v=q.vuole,o=offerta(),p=S.p[scena.c];if(manca(q).length)return;
 for(const k in v){S.inv[k]-=v[k];S.pre[k]=q.pregio?S.pre[k]-v[k]:Math.min(S.pre[k],S.inv[k])}
 dai(o);scena.r+=2;if(p.t>0){scena.r+=2;avviso('Parola mantenuta. Rispetto +2')}p.t=0;SU.ok();vola(1,Object.keys(o).map(ICO));
 p.r=Math.max(0,p.r+scena.r);p.v++;p.a=0;const g1=grado();salva();testata();
 scena.fase='attendi';for(;(p.d||0)<g1;)scena.doni.push(p.d=(p.d||0)+1);   /* d = regali già dati */scena.fatto=1;fronte();di(q.poi,'contento',()=>{scena.fase='premio';fronte()});
}
const dai=o=>{for(const k in o)if(k=='spore')S.spore+=o[k];else if(k=='guardia'){S.guardia=Math.min(240,S.guardia+o[k]*durata());S.vasi.forEach(v=>{if(v&&v.p)v.a=1})}else if(k[0]=='s')S.semi[k.slice(2)]+=o[k];else S.brodi[k.slice(2)]+=o[k]};
const EFFETTI={zorbo:{2(){if(!S.vasi[2])S.vasi[2]={p:null}},3(){S.semi.occhio+=2}},nebula:{1(){S.brodi.stella++},2(){S.migl.nonna=1},3(){for(const k in S.brodi)S.brodi[k]+=2}},kaktus:{1(){S.migl.porta=1},2(){S.migl.turni=1},3(){S.migl.tubi=1}}};
function premio(){
 if(!scena.doni.length){esce();return}
 const n=scena.doni.shift(),[t,a]=scena.g.doni[n],e=EFFETTI[scena.c][n];e&&e();scena.fase='attendi';fronte();salva();testata();disegna();
 if(scena.c=='zorbo'&&n==1)dopo=a;else avviso(a);SU.ok();di(t,'contento',()=>{scena.fase='premio';fronte()});
}
function promette(si){const p=S.p[scena.c];p.a=1;p.t=si?scena.o.tempo:0;if(scena.r)p.r=Math.max(0,p.r+scena.r);salva();testata();scena.fase='attendi';fronte();di(si?scena.g.promette:scena.g.onesto,si?'contento':'neutro',()=>{scena.fase='premio';fronte()})}
function rinvia(){const p=S.p[scena.c];salta=scena.c;p.a=1;if(scena.r)p.r=Math.max(0,p.r+scena.r);salva();esce()}
function esce(){const f=scena.fatto&&!S.fine&&CHI.every(c=>S.p[c].v>=GENTE[c].visite.length);if(f)S.fine=1;clearInterval(scritto);scritto=null;scena=null;$('nube').classList.remove('on');$('mondo').classList.remove('dentro','tocca');modo=f?'fine':'casa';conto=f?30:12;testata();disegna();fronte();if(dopo){const a=dopo;dopo='';setTimeout(()=>{avviso(a);SU.ok()},700)}}
/* piante */
function vaso(i){
 const v=S.vasi[i];if(modo=='versa'){versa(i);return}sel=i;
 if(!v){avviso('Il terzo vaso arriva quando Zorbo ti ritiene affidabile.');return}
 if(!v.p){modo=scena?modo:'semi';if(scena)avviso('Prima finisci con '+scena.g.n+'.');else fronte();return}
 if(v.g>=1){const n=(2+(v.f==2?1:0)+S.migl.terra)*(v.x||1),cur=!v.s;S.inv[v.p]+=n;if(cur)S.pre[v.p]+=n;S.spore+=PIANTE[v.p].sp;if(v.p!='viola')S.semi[v.p]++;vola(i,[...Array(n).fill('fiore-'+v.p),'spora']);avviso(`${n} fiori di ${PIANTE[v.p].n}${cur?' curati':''}, ${PIANTE[v.p].sp} Spore${v.p!='viola'?' e il suo seme':''}`);SU.ok();S.vasi[i]={p:null};S.aiuto=Math.max(S.aiuto,2);if(!scena&&modo!='semi')modo='casa'}
 else if(v.f==1){v.f=2;vola(i,['foglia-secca']);avviso('Foglia secca tolta: un fiore in più al raccolto');SU.ok()}
 else if(v.a<.75){v.a=1;vola(i,['goccia','goccia']);SU.acqua()}
 else avviso(`${PIANTE[v.p].n}: ${Math.ceil((1-v.g)*PIANTE[v.p].tempo/vel())} secondi. Non ha sete.`);
 salva();testata();disegna();fronte();
}
function pianta(p){const v=S.vasi[sel];if(!v||v.p)return;if(p!='viola'){if(!S.semi[p])return;S.semi[p]--}S.vasi[sel]={p,g:0,a:.6,f:0};modo='casa';SU.acqua();salva();disegna();fronte()}
const vel=()=>1+S.migl.lampada*.35+S.migl.nonna*.2;
const puo=(v,k)=>v&&v.p&&v.g<1&&!(k=='rugiada'&&v.r)&&!(k=='stella'&&v.x);
function versa(i){
 const v=S.vasi[i],k=mestolo;if(!puo(v,k)||!S.brodi[k]){avviso(v&&v.p?'A questa pianta non serve.':'Qui non c\'è niente che cresce.');return}
 S.brodi[k]--;if(k=='cometa')v.g=Math.min(1,v.g+.45);if(k=='rugiada'){v.r=1;v.a=1}if(k=='stella')v.x=2;
 vola(i,['brodo-'+k,'brodo-'+k]);SU.acqua();avviso(BRODI[k].n+': '+BRODI[k].e);if(!S.brodi[k])modo='casa';salva();disegna();fronte();
}
let mestolo='cometa';const orologio=s=>{s=Math.ceil(s);return Math.floor(s/60)+':'+String(s%60).padStart(2,'0')};
function disegna(){
 const O=CHI.filter(c=>S.p[c].t>0),st=(S.guardia>0?`<span class="bollo" role="img" aria-label="Kaktus fa la guardia">${img('guardia')}${orologio(S.guardia)}</span>`:'')+O.map(c=>`<span class="bollo" role="img" aria-label="Promessa a ${GENTE[c].n}">${img(c+'-mini','tondo')}${orologio(S.p[c].t)}</span>`).join('');
 if($('stato').dataset.h!=st){$('stato').dataset.h=st;$('stato').innerHTML=st}
 S.vasi.forEach((v,i)=>{const e=$('v'+i),k=v?v.p||'vuoto':'no';
  if(e.dataset.k!=k){e.dataset.k=k;e.innerHTML=k=='no'?'<span class="posto">Vaso<br>in arrivo</span>':img('vaso')+(v.p?`<span class="dond">${img('pianta-foglie','fg')}${img(PIANTE[v.p].img,'fi')}</span>`:'')+'<span class="s"></span><span class="barra"><i></i></span>'}
  if(!v){e.className='vaso';e.setAttribute('aria-label','Posto per il terzo vaso');return}
  const pr=v.p&&v.g>=1,st=v.p&&!pr&&v.a<=.3,fo=v.p&&!pr&&v.f==1;
  e.className='vaso'+(pr?' pronta':'')+(st?' sete':'')+(modo=='versa'?(puo(v,mestolo)?' vivo':''):pr||st||fo||!v.p&&!scena?' vivo':'');
  e.setAttribute('aria-label',v.p?`${PIANTE[v.p].n}, ${pr?'pronta da raccogliere':fo?'foglia secca da togliere':st?'ha sete':'cresce, '+Math.floor(v.g*100)+'%'}`:'Vaso vuoto, pianta un seme');
  const s=pr?'':fo?'foglia-secca':st?'goccia':!v.p&&!scena?'seme':'',se=e.querySelector('.s');if(se.dataset.s!=s){se.dataset.s=s;se.innerHTML=s?img(s,'segno'):''}
  e.querySelector('.barra').style.visibility=v.p?'':'hidden';
  if(v.p){const a=e.querySelector('.fg'),b=e.querySelector('.fi'),g=v.g;a.style.transform=`scale(${.2+Math.min(1,g/.6)*.8})`;const h=Math.max(0,Math.min(1,(g-.5)/.5));b.style.opacity=h>0?1:0;b.style.transform=`scale(${.62+h*.38})`;a.style.opacity=h>.9?0:1;e.querySelector('i').style.width=(st?v.a:g)*100+'%'}
 });
}
/* testata e fronte del bancone */
function testata(){
 $('spore').textContent=S.spore;const c=chi(),G=GENTE[c].gradi,g=grado(c),a=G[g][0],b=G[g+1];$('viso').src=`img/${c}-mini.webp`;$('grado').textContent=GENTE[c].n+': '+G[g][1].toLowerCase();$('ri').style.width=(b?(S.p[c].r-a)/(b[0]-a)*100:100)+'%';
 if(!scena)$('mondo').classList.toggle('riparato',grado('zorbo')>=1);
 $('suono').setAttribute('aria-pressed',suono);$('suono').innerHTML=`<svg viewBox="0 0 24 24" fill="none" stroke="${suono?'#b6f04a':'#cdbfa8'}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M4 9v6h4l5 4V5L8 9Z" fill="${suono?'#b6f04a':'#cdbfa8'}"/>${suono?'<path d="M16.5 9q2 3 0 6M19.5 6.500q4 5.500 0 11"/>':'<path d="M17 9.500l5 5M22 9.500l-5 5"/>'}</svg>`;
}
const b=(a,t,c='',x='')=>`<button class="b ${c}" data-a="${a}" ${x}>${t}</button>`;
const roba=(o,q)=>'<div class="roba">'+Object.entries(o).map(([k,n])=>`<span class="${q&&ho(k,q)<n?'no':''}">${img(ICO(k),q&&q.pregio?'cura':'')}<span>${q?`${Math.min(ho(k,q),n)} di ${n}`:'× '+n}</span></span>`).join('')+'</div>';
const elenco=o=>Object.entries(o.vuole).map(([k,n])=>`${n} ${PIANTE[k].n}${o.pregio?' curata':''}`).join(', ');
const richieste=()=>CHI.filter(c=>S.p[c].a).map(c=>`${GENTE[c].n} aspetta <b>${elenco(ordine(c))}</b>${S.p[c].t>0?', promessi entro '+min(S.p[c].t):''}`).join('<br>');
function consiglio(){
 if(bussa())return '<b>Bussano.</b> Tocca la porta per aprire.';
 const v=S.vasi.filter(Boolean);
 if(v.some(x=>x.p&&x.g>=1))return 'Il bordo arancio dice cosa puoi toccare. <b>Una pianta è pronta:</b> toccala per raccogliere.';
 if(v.some(x=>x.p&&x.f==1))return '<b>Una foglia si è seccata.</b> Toglila e avrai un fiore in più.';
 if(v.some(x=>x.p&&x.a<=.3))return '<b>Una pianta ha sete.</b> Toccala per bagnarla: se si secca, il fiore non vale come curato.';
 if(v.some(x=>!x.p))return '<b>Hai un vaso vuoto.</b> Toccalo e scegli un seme.';
 const q=richieste();if(q)return q;
 return 'Le piante crescono. Tutto tranquillo, per ora.';
}
function fronte(){
 const e=$('fronte');let h='';$('mensola').classList.toggle('vivo',modo=='casa'&&S.vasi.some(v=>v&&!v.p));$('porta').classList.toggle('vivo',bussa());
 if(modo=='casa')h=`<p id="cons">${consiglio()}</p><div class="file tre">${b('frigo',img('fiore-viola')+'Scorta','ico')}${b('semi',img('seme')+'Semi','ico')}${b('banco',img('goccia')+'Attrezzi','ico')}</div>${Object.values(S.brodi).some(Boolean)&&!bussa()?`<div class="file" style="margin-top:0">${b('brodi',img('brodo-cometa')+'Brodi di Nonna Nebula','ico')}</div>`:''}${bussa()?`<div class="file" style="margin-top:0">${b('apri','Apri la porta','f')}</div>`:''}`;
 else if(modo=='frigo')h=`<p>${Object.keys(PIANTE).map(k=>`${PIANTE[k].n}: <b>${S.inv[k]}</b>${S.pre[k]?` (${S.pre[k]} curat${S.pre[k]>1?'i':'o'})`:''}`).join('<br>')}</p><p>${richieste()||'Il frigo respira piano. Per ora nessuna richiesta.'}</p><div class="file">${b('casa','Chiudi il frigo')}</div>`;
 else if(modo=='brodi')h=`<p>Un mestolo per pianta, mentre cresce. Quale versi?</p><div class="file tre">${Object.keys(BRODI).map(k=>b('mestolo',`${img('brodo-'+k)}<small>${BRODI[k].e}, × ${S.brodi[k]}</small>`,'br',`data-k="${k}" aria-label="${BRODI[k].n}, ${S.brodi[k]}" ${S.brodi[k]?'':'disabled'}`)).join('')}</div><div class="file" style="margin-top:0">${b('casa','Indietro')}</div>`;
 else if(modo=='versa')h=`<p><b>${BRODI[mestolo].n}</b>, ne hai ${S.brodi[mestolo]}. ${S.vasi.some(v=>puo(v,mestolo))?'Tocca una pianta che cresce.':'Ora non c\'è nessuna pianta a cui darlo.'}</p><div class="file">${b('brodi','Rimetti il mestolo')}</div>`;
 else if(modo=='semi'){const libero=S.vasi.findIndex(v=>v&&!v.p);if(!(S.vasi[sel]&&!S.vasi[sel].p))sel=libero;
  h=`<p>${libero<0?'I vasi sono tutti occupati. Ecco i semi che hai.':'Cosa pianti nel vaso '+['a sinistra','al centro','a destra'][sel]+'?'}</p><div class="file tre">${Object.keys(PIANTE).map(k=>{const n=k=='viola'?1:S.semi[k];return b('pianta',`${PIANTE[k].n}<small>${k=='viola'?'sempre':n?'× '+n:'dal baratto'}, ${Math.round(PIANTE[k].tempo/vel())} s</small>`,'v',`data-k="${k}" ${n&&libero>=0?'':'disabled'}`)}).join('')}</div><div class="file" style="margin-top:0">${b('casa','Indietro')}</div>`}
 else if(modo=='banco')h=`<p>Con le Spore migliori la tana. Ne hai <b>${S.spore}</b>.</p><div class="file tre">${[['acqua','Vasi col fondo','sete più lenta',25],['lampada','Lampada viola','crescita +35%',45],['terra','Terra grassa','un fiore in più',80]].map(([k,t,d,c])=>b('migliora',`${t}<small>${S.migl[k]?'fatto':d+', '+c+' Spore'}</small>`,S.migl[k]?'':'v',`data-k="${k}" data-c="${c}" ${S.migl[k]||S.spore<c?'disabled':''}`)).join('')}</div><div class="file" style="margin-top:0">${b('casa','Indietro')}${PUO.kaktus()||bussa()?'':b('invita','Solo per questa prova<small>fai bussare subito Kaktus</small>')}</div>`;
 else if(modo=='fine')h=`<p><b>La storia di prova finisce qui.</b> Puoi continuare: Zorbo, Nonna Nebula e Kaktus tornano con altri scambi. Il prossimo a bussare sarà DJ Micelio, quando sarà disegnato.</p><div class="file due">${b('casa','Continua','v')}${b('daccapo','Ricomincia da zero')}</div>`;
 else if(modo=='visita'&&scena){const s=scena;
  if(s.fase=='attendi')h=`<div class="file">${b('salta','Salta','','style="opacity:.75"')}</div>`;
  else if(s.fase=='parla')h=`<div class="file">${s.o.parla[s.n].s.map((c,i)=>b('scegli',c.t,'scelta',`data-i="${i}"`)).join('')}</div>`;
  else if(s.fase=='avanti')h=`<div class="file">${b('avanti',s.n<s.o.parla.length?'Continua':'Parliamo dello scambio','f')}</div>`;
  else if(s.fase=='premio')h=`<div class="file">${b('premio',s.doni.length?s.g.tieni:s.g.ciao,'f')}</div>`;
  else if(s.fase=='baratto'){const m=manca(s.o),TT=s.g.tratta,kk=Object.keys(TT).filter(k=>!TT[k].una||!s.una),fin=s.chiusa||s.passo>=3;
   h=`<div class="scambio"><div><h3>${s.o.pregio?'Tu dai, curati':'Tu dai'}</h3>${roba(s.o.vuole,s.o)}</div><svg viewBox="0 0 30 40" fill="none" stroke="#f08a3c" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"><path d="M4 13H25L18 6M26 27H5L12 34"/></svg><div><h3>${s.g.b||s.g.n} dà</h3>${roba(offerta())}</div></div>
   ${s.g.unica?`<p class="nota">${S.p[s.c].t>0?'Parola mantenuta: 12 Spore in più.':'Offerta unica.'} Un turno di guardia: ${durata()} secondi senza sete${S.guardia+(s.o.offre.guardia||0)*durata()>240?', fino a 4 minuti in tutto':''}.</p>`:fin?'':`<div class="file ${kk.length<3?'due':'tre'}" style="margin-top:0">${kk.map(k=>b('tratta',`${TT[k].t}<small>${TT[k].e}</small>`,'',`data-k="${k}"`)).join('')}</div>`}
   ${s.g.unica&&m.length&&!S.p[s.c].a?`<div class="file due">${b('onesto','Non prometto<small>nessun rancore</small>')}${b('prometti',`Hai la mia parola<small>entro ${min(s.o.tempo)}</small>`,'v')}</div>`:`<div class="file due">${b('rinvia',m.length?'Torna quando ce l\'ho':'Non ora')}${b('affare',m.length?`Ti mancano<small>${m.join(', ')}</small>`:'Affare fatto','v',m.length?'disabled':'')}</div>`}`}}
 if(e.dataset.h!=h){e.dataset.h=h;const a=document.activeElement,k=a&&e.contains(a)&&a.dataset.a;e.innerHTML=h;if(k){const n=e.querySelector(`[data-a="${k}"]:not(:disabled)`)||e.querySelector('.b:not(:disabled)');n&&n.focus({preventScroll:true})}}
}
const AZ={apri,brodi(){modo='brodi';disegna();fronte()},mestolo(d){mestolo=d.k;modo='versa';disegna();fronte()},gente(){if(!scena){const l=CHI.filter(noto);if(l.length<2){avviso('Per ora conosci solo Zorbo.');return}mira=l[(l.indexOf(chi())+1)%l.length];testata()}},prometti(){promette(1)},onesto(){promette(0)},invita(){S.invito=1;conto=0;modo='casa';salva();chiama();disegna();fronte()},frigo(){if(!scena){modo=modo=='frigo'?'casa':'frigo';fronte()}},semi(){if(!scena){modo='semi';fronte()}},banco(){modo='banco';fronte()},casa(){modo='casa';disegna();fronte()},vaso(d){vaso(+d.i)},pianta(d){pianta(d.k)},
 migliora(d){if(S.spore<+d.c||S.migl[d.k])return;S.spore-=+d.c;S.migl[d.k]=1;SU.ok();salva();testata();fronte()},scegli(d){scegli(+d.i)},avanti(){battuta()},premio,affare,rinvia,tratta(d){tratta(d.k)},salta(){finisci&&finisci()},
 daccapo(){S=nuovo();mira='';dopo='';salva();conto=6;modo='casa';testata();disegna();fronte()},suono(){suono=!suono;if(suono){try{ac=ac||new(window.AudioContext||webkitAudioContext)();ac.resume()}catch(e){suono=false}SU.ok()}testata()}};
document.addEventListener('click',ev=>{const t=ev.target.closest('[data-a]');if(t&&!t.disabled)AZ[t.dataset.a](t.dataset);else if(finisci&&ev.target.closest('#scena'))finisci()});
/* tempo: solo a pagina visibile */
let ult=performance.now();
function passo(dt){
 const ferma=S.guardia>0||scena&&S.migl.porta;S.guardia=Math.max(0,S.guardia-dt);
 if(!scena&&!bussa())CHI.forEach(c=>{const p=S.p[c];if(p.t>0){p.t-=dt;if(p.t<=0){if(manca(ordine(c)).length){p.t=-1;p.r=Math.max(0,p.r-2);avviso('Promessa scaduta. '+GENTE[c].no+'. Rispetto -2');SU.no();salva();testata()}else p.t=1}}});
 S.vasi.forEach(v=>{if(!v||!v.p||v.g>=1)return;const t=PIANTE[v.p].tempo;if(!v.r&&!ferma)v.a=Math.max(0,v.a-dt/(S.migl.acqua?60:30)/(S.migl.tubi?2:1));if(v.a<=0)v.s=1;else v.g=Math.min(1,v.g+dt*vel()/t);if(v.f==0&&v.g>.42)v.f=v.p=='viola'&&S.p.zorbo.v==0?0:1;if(v.f==1&&v.g>=1){v.f=0;v.s=1}});
 if(!scena&&!bussa()){if(prossimo())conto-=dt;if(conto<=0){conto=12;chiama()}}
}
setInterval(()=>{const n=performance.now(),dt=Math.min(1,(n-ult)/1000);ult=n;if(document.hidden)return;passo(dt);disegna();if(modo=='casa'||modo=='versa'){fronte()}else if(scena&&scena.fase=='baratto')fronte();else $('porta').classList.toggle('vivo',bussa())},250);
setInterval(()=>{if(!document.hidden)salva();if(bussa()&&!document.hidden)SU.toc()},5200);
addEventListener('pagehide',salva);
function avvia(d){try{const x=valido(d)?d:JSON.parse(localStorage.getItem(CH));if(valido(x)){const n=nuovo();if(!x.p)x.p={zorbo:{r:x.risp||0,v:x.visita||0,a:x.attesa?1:0},nebula:n.p.nebula};S={...n,...x,p:Object.fromEntries(CHI.map(c=>[c,{...n.p[c],...x.p[c]}])),pre:{...n.pre,...x.pre},brodi:{...n.brodi,...x.brodi},inv:{...n.inv,...x.inv},semi:{...n.semi,...x.semi},migl:{...n.migl,...x.migl}}}for(const [k,n] of [['brace',1],['occhio',3]])if(S.p.zorbo.v>=n&&!S.semi[k]&&!S.inv[k]&&!S.vasi.some(v=>v&&v.p==k))S.semi[k]=1;CHI.forEach(c=>{if(S.p[c].d==null)S.p[c].d=grado(c)})}catch(e){}testata();disegna();fronte()}
const hot=window.claude&&window.claude.hot;if(hot&&hot.snapshot)hot.snapshot(()=>S);hot&&hot.ready?hot.ready(avvia):avvia(hot&&hot.data);
window.__orto={get S(){return S},get scena(){return scena},get modo(){return modo},passo:s=>{for(let i=0;i<s*4;i++)passo(.25);disegna();fronte()}};
}
