/* Testi e baratti. f = faccia, s = scelte (r = rispetto, d = risposta di Zorbo) */
const PIANTE={
 viola:{n:'Viola Notte',img:'pianta-comune',tempo:36,sp:4},
 brace:{n:'Brace Lenta',img:'pianta-brace',tempo:55,sp:7},
 occhio:{n:'Occhio Pigro',img:'pianta-occhio',tempo:100,sp:15}
};
const GRADI=[[0,'Sconosciuto'],[4,'Faccia nota'],[9,'Affidabile'],[15,'Di casa']];
const VISITE=[
 {parla:[
  {t:'Tre occhi, e nessuno dei tre ha trovato un campanello.',s:[
   {t:'È rotto. Come tutto, qui sotto.',r:1,f:'contento',d:'Onesto. Mi piacciono i posti che non fingono.'},
   {t:'Chi ti manda?',r:0,d:'Il naso. Lavora più di me, e si lamenta meno.'},
   {t:'Siamo chiusi.',r:-1,f:'duro',d:'Chiusi. Con la porta aperta e la luce accesa. Va bene.'}]},
  {t:'Zorbo. Giro per i garage del settore e annuso l\'aria. Di solito sa di muffa. Qui no.',s:[
   {t:'Merito della Viola Notte. La curo io.',r:1,f:'contento',d:'Si sente. Chi la cura di fretta la fa sapere di cartone.'},
   {t:'È il frigorifero. Respira.',r:1,d:'Allora trattalo bene. Quelli che respirano ricordano tutto.'}]},
  {f:'neutro',t:'Mi servono due fiori di Viola Notte. Non compro e non vendo: scambio.'}],
  vuole:{viola:2},offre:{spore:12,s_brace:1},
  poi:'Il seme è di Brace Lenta. Cresce quando le pare. Un po\' come me.'},
 {parla:[
  {t:'La Brace è uscita dalla terra. L\'ho sentita da due corridoi più in là.',s:[
   {t:'Hai l\'udito buono.',r:0,d:'No. È lei che si lamenta forte.'},
   {t:'Mi stavi spiando?',r:0,f:'duro',d:'Ho tre occhi. Guardare non è un hobby, è una condizione.'},
   {t:'Le ho parlato tutto il tempo.',r:1,f:'contento',d:'Bravo. Alle piante si parla. Alle guardie no.'}]},
  {t:'Ho un cliente. Anzi, un amico di un amico. Vuole la Brace, e io gli devo un favore.',s:[
   {t:'Che favore?',r:1,d:'Mi ha prestato una scala. Undici anni fa. Ce l\'ho ancora.'},
   {t:'Non voglio guai.',r:0,d:'Neanch\'io. Per questo arrivo sempre in ritardo.'}]}],
  vuole:{brace:2},offre:{spore:26,s_brace:2},
  poi:'La scala gliela riporto domani. Forse.'},
 {parla:[
  {t:'Stavolta niente giri di parole. Ho una cosa che non mostro a nessuno.',s:[
   {t:'Allora perché a me?',r:1,f:'contento',d:'Perché l\'hai chiesto invece di allungare la mano.'},
   {t:'Fammi vedere.',r:0,d:'Con calma. La fretta fa rumore.'}]},
  {t:'Un seme di Occhio Pigro. Quando fiorisce, ti guarda. Non giudica. Quasi mai.',s:[
   {t:'Lo tratterò come un ospite.',r:1,f:'contento',d:'Allora è già a casa sua.'},
   {t:'E se mi mette a disagio?',r:0,d:'Ti abitui. Io mi guardo allo specchio ogni mattina, con tre.'}]}],
  vuole:{viola:3,brace:1},offre:{spore:10,s_occhio:1},
  poi:'Poca acqua, tanta pazienza. E non fissarlo per primo.'},
 {parla:[
  {t:'Mi sento osservato.',s:[
   {t:'È lui. Ti ha riconosciuto.',r:1,f:'contento',d:'Eravamo vicini di vaso. Storia lunga.'},
   {t:'Sarà la coscienza.',r:1,d:'Quella l\'ho barattata anni fa. Affare pessimo.'}]},
  {t:'Me ne serve uno. Non per me: c\'è una signora, giù al Mercato delle Muffe, che vuole vederlo prima di venire qui.',s:[
   {t:'Una signora?',r:0,d:'Nonna Nebula. Non chiederle mai cosa c\'è nella pentola.'},
   {t:'Portala quando vuoi.',r:1,f:'contento',d:'Attento a cosa prometti. Quella si ferma a cena.'}]}],
  vuole:{occhio:1},offre:{spore:60,s_occhio:2},
  poi:'Lascia la porta socchiusa. Quando Nebula bussa, non bussa due volte.',fine:1}
];
const GIRI=[
 {parla:[{t:'Passavo. Cioè, no: sono venuto apposta.',s:[{t:'Siediti, se trovi una sedia.',r:1,f:'contento',d:'Sto in piedi. Le sedie qui hanno troppi ricordi.'},{t:'Cosa ti serve?',r:0,d:'Dritto al punto. Apprezzo.'}]}],vuole:{viola:3},offre:{spore:22},poi:'Bella mano. Si vede dai fiori.'},
 {parla:[{t:'Il tuo frigo mi ha salutato per primo.',s:[{t:'È più educato di me.',r:1,f:'contento',d:'E più freddo. Sotto pressione è una qualità.'},{t:'Lo fa con tutti.',r:0,d:'Peccato. Mi ero illuso.'}]}],vuole:{brace:2,viola:1},offre:{spore:34,s_brace:1},poi:'Se chiedono, io non c\'ero. Se insistono, ero altrove.'},
 {parla:[{t:'Giornata storta. Ho litigato con un ascensore.',s:[{t:'Chi ha vinto?',r:1,f:'contento',d:'Sono salito a piedi. Fai tu.'},{t:'Capita.',r:0,d:'A me, il martedì.'}]}],vuole:{brace:1,occhio:1},offre:{spore:64,s_occhio:1},poi:'Il fiore migliore del corridoio. Non dirlo agli altri fiori.'}
];
const TRATTA={
 calma:{t:'Con calma',e:'poco di più',p:1,k:1,d:['Mh. Ragionevole. Aggiungo qualcosa.','Vuoi anche le scarpe? Aggiungo, ma mi pesa.','Questo è il fondo della tasca.']},
 duro:{t:'Fai il duro',e:'di più, ma rischi',p:2,k:2,d:['Hai la voce di uno che ci crede. Va bene.','Alzi la voce in casa tua. È un tuo diritto. Uno solo.','Basta così.']},
 ridi:{t:'Scherzaci su',e:'lo calma',p:0,k:-1,d:['Ah. Non rido mai: segnati la data.']}
};
const ROTTA='No. Hai tirato troppo e l\'elastico è mio. Vale la prima offerta.';
