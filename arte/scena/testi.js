/* Testi e baratti. f = faccia, s = scelte (r = rispetto, d = risposta), pregio = solo fiori curati */
const PIANTE={
 viola:{n:'Viola Notte',img:'pianta-comune',tempo:36,sp:4},
 brace:{n:'Brace Lenta',img:'pianta-brace',tempo:55,sp:7},
 occhio:{n:'Occhio Pigro',img:'pianta-occhio',tempo:100,sp:15}
};
const GRADI_Z=[[0,'Faccia nuova'],[4,'Faccia nota'],[9,'Affidabile'],[15,'Di casa']];
const VISITE_Z=[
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
   {t:'Le ho parlato tutto il tempo.',r:1,f:'contento',d:'Giusto. Alle piante si parla. Alle guardie no.'}]},
  {t:'Ho un cliente. Anzi, un amico di un amico. Vuole la Brace, e io gli devo un favore.',s:[
   {t:'Che favore?',r:1,d:'Mi ha prestato una scala. Undici anni fa. Ce l\'ho ancora.'},
   {t:'Non voglio guai.',r:0,d:'Neanch\'io. Per questo arrivo sempre in ritardo.'}]}],
  vuole:{brace:2},offre:{spore:26,s_brace:2},
  poi:'La scala la riporto domani. Forse. Ah: una signora mi ha chiesto di te. Nebula. Con educazione, mi raccomando.'},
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
  {t:'Me ne serve uno. Ho un debito con Nebula, e lei i debiti li conta col mestolo.',s:[
   {t:'Cosa le devi?',r:0,d:'Una risposta. Mi aveva chiesto se la minestra era buona.'},
   {t:'Meglio pagare, allora.',r:1,f:'contento',d:'Vedo che l\'hai conosciuta.'}]}],
  vuole:{occhio:1},offre:{spore:60,s_occhio:2},
  poi:'Se chiede, dille pure che la minestra era ottima. Se insiste, squisita.'}
];
const GIRI_Z=[
 {parla:[{t:'Passavo. Cioè, no: sono venuto apposta.',s:[{t:'Siediti, se trovi una sedia.',r:1,f:'contento',d:'Sto in piedi. Le sedie qui hanno troppi ricordi.'},{t:'Cosa ti serve?',r:0,d:'Dritto al punto. Apprezzo.'}]}],vuole:{viola:3},offre:{spore:22},poi:'Bella mano. Si vede dai fiori.'},
 {parla:[{t:'Il tuo frigo mi ha salutato per primo.',s:[{t:'È più educato di me.',r:1,f:'contento',d:'E più freddo. Sotto pressione è una qualità.'},{t:'Lo fa con tutti.',r:0,d:'Peccato. Mi ero illuso.'}]}],vuole:{brace:2,viola:1},offre:{spore:34,s_brace:1},poi:'Se chiedono, io non c\'ero. Se insistono, ero altrove.'},
 {parla:[{t:'Giornata storta. Ho litigato con un ascensore.',s:[{t:'Chi ha vinto?',r:1,f:'contento',d:'Sono salito a piedi. Fai tu.'},{t:'Capita.',r:0,d:'A me, il martedì.'}]}],vuole:{brace:1,occhio:1},offre:{spore:64,s_occhio:1},poi:'Il fiore migliore del corridoio. Non dirlo agli altri fiori.'}
];
const TRATTA_Z={
 calma:{t:'Con calma',e:'poco di più',p:1,k:1,d:['Mh. Ragionevole. Aggiungo qualcosa.','Vuoi anche le scarpe? Aggiungo, ma mi pesa.','Questo è il fondo della tasca.']},
 duro:{t:'Fai il duro',e:'di più, ma rischi',p:2,k:2,d:['Hai la voce di uno che ci crede. Va bene.','Alzi la voce in casa tua. È un tuo diritto. Uno solo.','Basta così.']},
 ridi:{t:'Scherzaci su',e:'lo calma',p:0,k:-1,d:['Ah. Non rido mai: segnati la data.']}
};
const ROTTA_Z='No. Hai tirato troppo e l\'elastico è mio. Vale la prima offerta.';

const VISITE_N=[
 {parla:[
  {t:'Permesso. Ho bussato una volta sola: due è insistere, tre è elemosinare.',s:[
   {t:'Prego, si accomodi.',r:1,f:'contento',d:'Educazione. Cominciavo a crederla estinta.'},
   {t:'Lei è Nebula?',r:0,d:'Nonna Nebula. "Nonna" non è un\'età, tesoro. È un grado.'},
   {t:'Zorbo mi ha messo in guardia.',r:0,d:'Zorbo mette in guardia tutti. È così che è ancora vivo.'}]},
  {t:'Che profumo. Qui qualcuno cura le piante, oppure le piante curano qualcuno.',s:[
   {t:'Un po\' e un po\'.',r:1,f:'contento',d:'Risposta giusta. Non ce ne sono molte.'},
   {t:'Cosa c\'è nella pentola?',r:-1,f:'duro',d:'Nella pentola, tesoro, c\'è l\'ultimo che l\'ha chiesto. Scherzo. Forse.'}]},
  {t:'Vorrei due fiori di Viola Notte. Ma curati: mai assetati, mai una foglia secca addosso. Io li sento, i maltrattamenti.'}],
  vuole:{viola:2},pregio:1,offre:{spore:8,b_cometa:2},
  poi:'Brodo di cometa. Un mestolo e la pianta si sbriga. Alla pianta, ho detto. Non a te.'},
 {parla:[
  {t:'Hai la faccia di chi ha saltato la cena. Hai mangiato?',s:[
   {t:'Sì, grazie.',r:0,d:'Bugia piccola. La metto da parte con le altre.'},
   {t:'Non ancora.',r:1,f:'contento',d:'Sincerità. Con poco sale, ma sincerità.'}]},
  {t:'Quest\'occhio vede te. L\'altro vede come va a finire.',s:[
   {t:'E come va a finire?',r:0,d:'Bene, se annaffi. Come quasi tutto.'},
   {t:'Preferisco non saperlo.',r:1,f:'contento',d:'Saggezza. Chi lo sa prima si annoia durante.'}]}],
  vuole:{brace:2},pregio:1,offre:{spore:16,b_rugiada:2},
  poi:'Brodo di rugiada. La pianta che lo assaggia non ha più sete. E se passa Kowalski, digli di pulirsi le spine prima di entrare.'},
 {parla:[
  {t:'Ho sentito che ospiti un Occhio Pigro. Io lo conoscevo da seme.',s:[
   {t:'Vuole salutarlo?',r:1,f:'contento',d:'Già fatto. Ha abbassato la palpebra per primo.'},
   {t:'Chi gliel\'ha detto?',r:0,d:'Il tuo frigorifero. Respira, e chi respira parla.'}]},
  {t:'Ne metterei uno in pentola. Con rispetto, s\'intende: da me non si spreca niente e non si dimentica nessuno.'}],
  vuole:{occhio:1},pregio:1,offre:{spore:40,b_stella:2,s_occhio:1},
  poi:'Brodo di stella: raddoppia il raccolto. Il barattolo lo rivoglio. La stella puoi tenerla.'}
];
const GIRI_N=[
 {parla:[{t:'Ero di strada. La mia strada, si capisce.',s:[{t:'È sempre la benvenuta.',r:1,f:'contento',d:'Lo so. Ma fa piacere sentirlo ogni volta.'},{t:'Ha di nuovo la pentola.',r:0,d:'La pentola ha me, tesoro. È diverso.'}]}],vuole:{viola:3},pregio:1,offre:{spore:14,b_cometa:2},poi:'Copriti, quando esci. Nel corridoio c\'è corrente, e non viene da fuori.'},
 {parla:[{t:'Ho un bigodino in ritardo di mezza orbita. Brutto segno.',s:[{t:'Posso aiutarla?',r:1,f:'contento',d:'Hai già aiutato. Si è rimesso a girare.'},{t:'Segno di cosa?',r:0,d:'Di vento. O di Zorbo. Di solito di Zorbo.'}]}],vuole:{brace:2,viola:1},pregio:1,offre:{spore:20,b_rugiada:1,b_stella:1},poi:'Mestolo piccolo, mi raccomando. Con le stelle si esagera in fretta.'}
];
const TRATTA_N={
 garbo:{t:'Con garbo',e:'poco di più',p:1,k:1,d:['Come chiedi bene. Un goccio in più, allora.','Hai avuto una buona nonna, si sente.','E con questo la pentola è asciutta.']},
 duro:{t:'Fai il duro',e:'se lo ricorda',p:2,k:1,r:-2,f:'duro',d:['Ma certo, tesoro. Come vuoi tu. Me lo segno.','Ecco. Prendi pure. Io non dimentico niente.','Tutto tuo. Dormi bene, stanotte.']},
 assaggio:{t:'Assaggia il brodo',e:'una volta sola',p:0,k:-1,r:1,una:1,f:'contento',d:['Coraggio. O fame. In cucina è la stessa cosa.']}
};
TRATTA_Z.ridi.una=1;TRATTA_Z.ridi.f='contento';
const ROTTA_N='Basta così, tesoro. La prima offerta era già generosa, e io non ripeto le ricette.';
/* Kaktus: una sola offerta, niente trattativa. Se manca qualcosa si dà la parola: tempo = secondi di gioco per mantenerla */
const VISITE_K=[
 {parla:[
  {t:'Kowalski. Le spine le ho pulite.',s:[
   {t:'Nonna Nebula sarà contenta.',r:1,f:'contento',d:'Lei non è mai contenta. È soddisfatta. Basta.'},
   {t:'Che hai fatto all\'occhio?',r:0,d:'Una porta. La porta sta peggio.'},
   {t:'Un abbraccio?',r:-1,f:'duro',d:'No. Per il tuo bene.'}]},
  {t:'Nove anni in orbita. Equipaggio: io e un vaso. Il vaso parlava di più.',s:[
   {t:'Ti manca il silenzio?',r:1,f:'contento',d:'Ogni volta che passa Zorbo.'},
   {t:'Com\'è, lassù?',r:0,d:'Buio. Pulito. Nessuno che bussa.'}]},
  {t:'Faccio un\'offerta sola. Non si tira. Se oggi non puoi, mi dai la tua parola. Io ci conto.'}],
  vuole:{viola:4},tempo:180,offre:{spore:20,guardia:2},
  poi:'Due turni di guardia. Finché ci sono io, qui nessuno ha sete.'},
 {parla:[
  {t:'Il fiore in testa è regolamentare. Ho il modulo.',s:[
   {t:'Ti sta bene.',r:1,f:'contento',d:'È regolamentare. Però grazie.'},
   {t:'Posso vedere il modulo?',r:0,d:'È rimasto in orbita. Per averlo serve un modulo.'}]},
  {t:'Dormo poco. Dopo nove anni di guardia uno resta ad ascoltare i tubi.',s:[
   {t:'Qui puoi riposare.',r:1,f:'contento',d:'Riposo in piedi. Ma l\'ho sentito.'},
   {t:'E i tubi cosa dicono?',r:0,d:'Che il tuo idraulico aveva fretta.'}]}],
  vuole:{brace:3},tempo:300,offre:{spore:32,guardia:2,s_brace:1},
  poi:'Ti copro le spalle. E i vasi.'},
 {parla:[
  {t:'L\'occhio è guarito a metà. L\'altra metà la tengo per ricordo.',s:[
   {t:'Colpa della porta bassa.',r:1,f:'contento',d:'Esatto. Lo dico da settimane.'},
   {t:'Ricordo di cosa?',r:0,d:'Che dovevo abbassarmi.'}]},
  {t:'Il vaso è ancora lassù. Fa la guardia da solo. Vorrei portargli compagnia.',s:[
   {t:'Come si chiama?',r:1,f:'contento',d:'Comandante.'},
   {t:'Quindi riparti?',r:0,d:'Vado e torno. Ho il modulo.'}]}],
  vuole:{occhio:2},tempo:420,offre:{spore:75,guardia:3,s_occhio:1},
  poi:'Se una notte vedi una luce ferma, siamo noi. Stiamo salutando.'}
];
const GIRI_K=[
 {parla:[{t:'Sono tornato. Comandante sta bene. Beve una volta al mese, come me.',s:[{t:'Salutamelo.',r:1,f:'contento',d:'Già fatto. Ha mosso una foglia.'},{t:'Una volta al mese?',r:0,d:'E mi sembra di esagerare.'}]}],vuole:{viola:3,brace:1},tempo:240,offre:{spore:32,guardia:2},poi:'Prendo il turno. Tu fai le tue cose.'},
 {parla:[{t:'In corridoio c\'era uno che spiava. Ora non c\'è.',s:[{t:'Grazie.',r:1,f:'contento',d:'Dovere.'},{t:'Che gli hai fatto?',r:0,d:'L\'ho guardato.'}]}],vuole:{brace:2,occhio:1},tempo:360,offre:{spore:70,guardia:3},poi:'Se torna, lo guardo di nuovo.'}
];
const BRODI={
 cometa:{n:'Brodo di cometa',e:'cresce di colpo'},
 rugiada:{n:'Brodo di rugiada',e:'niente sete'},
 stella:{n:'Brodo di stella',e:'raccolto doppio'}
};
const GENTE={
 zorbo:{n:'Zorbo',visite:VISITE_Z,giri:GIRI_Z,gradi:GRADI_Z,tratta:TRATTA_Z,rotta:ROTTA_Z,passo:{spore:7},colmo:{s_brace:1},torna:'Rieccomi. Il naso mi dice che ora ce l\'hai.',
  si:'Zorbo se lo ricorderà',no:'Zorbo l\'ha presa male',tieni:'Aspetta, che fai?',ciao:'Alla prossima',
  doni:{1:['Un\'ultima cosa. Quella O spenta mi dà fastidio da quando sono entrato. Appena esco, guarda su.','Zorbo ha riparato il neon ORTO.'],2:['Tieni, un vaso. Era di uno che non torna. Niente di grave: ha solo traslocato.','Hai un terzo vaso sul bancone.'],3:['Da oggi non busso. Cioè, busso. Ma per educazione.','Zorbo è di casa: ti lascia 2 semi di Occhio Pigro.']}},
 nebula:{n:'Nonna Nebula',visite:VISITE_N,giri:GIRI_N,gradi:[[0,'Faccia nuova'],[4,'A tavola'],[9,'Di famiglia'],[15,'Nel suo cuore']],tratta:TRATTA_N,rotta:ROTTA_N,passo:{spore:5},colmo:{b_cometa:1},torna:'Eccomi. Il mestolo ha tremato: vuol dire che sono pronti.',
  si:'Nonna Nebula approva',no:'Nonna Nebula se lo ricorda',tieni:'C\'è altro?',ciao:'Buonanotte, Nonna',
  doni:{1:['Ti lascio un assaggio. A chi si siede a tavola non si nega.','Hai 1 brodo di stella.'],2:['Ho messo un cucchiaio nella tua terra. Non cercarlo.','Il cucchiaio di Nebula: le piante crescono più in fretta, per sempre.'],3:['Se un giorno senti bollire e non c\'è la pentola, sono io che ti penso.','Nonna Nebula ti lascia 2 brodi per tipo.']}},
 kaktus:{n:'Kaktus Kowalski',b:'Kaktus',visite:VISITE_K,giri:GIRI_K,gradi:[[0,'Faccia nuova'],[4,'Parola buona'],[9,'Equipaggio'],[15,'Fratello di spine']],tratta:{},unica:1,parola:{spore:12},passo:{},colmo:{},
  torna:'Rieccomi. Senza fretta, come d\'accordo.',tenuta:'Hai detto che lo facevi. L\'hai fatto. Non capita spesso.',tardi:'In ritardo. Però ci sei.',
  promette:'Parola data. Io non la scrivo. La ricordo.',onesto:'Meglio un no chiaro che un sì storto. Torno quando li hai.',
  si:'Kaktus annuisce',no:'Kaktus non dimentica',tieni:'C\'è altro?',ciao:'A presto, Kowalski',
  doni:{1:['Quando apri la porta, ai vasi ci penso io. Tu parla.','Durante le visite le piante non hanno più sete.'],2:['Ho ripreso il passo di una volta. I turni li faccio più lunghi.','I turni di guardia ora durano 60 secondi.'],3:['Ho sistemato i tubi. L\'idraulico aveva fretta, io no.','Kaktus ha riparato i tubi: la sete arriva due volte più piano, per sempre.']}}
};
