# Nerofrequenza 101
Nerofrequenza 101 — Archivio italiano indipendente sui Depeche Mode, a cura di Salvatore Sinatra. 176 pagine con otto sezioni storiche, archivio dei singoli e galleria HD con discografia, guide all’ascolto, formazione, storia, cinema, suono e concerti. Fotografie live con licenze Creative Commons, ricerca locale e tema chiaro/scuro. Sito statico HTML, CSS e JavaScript su Netlify.

[Visita il sito](https://nerofrequenza101.netlify.app/)

## Contenuti
La homepage e gli otto indici originali collegano 167 pagine ricercabili. Oltre alle 92 schede iniziali, il sito include un indice dei singoli, cinque capitoli per decennio, 64 schede con 188 edizioni selezionate, quattro pagine fotografiche e il colophon. Le 27 edizioni discografiche comprendono 15 album di studio e 12 raccolte, remix e dischi dal vivo. Completano l’archivio 30 guide ai brani, sette capitoli storici, cinque profili, otto saggi visivi, dieci voci sul suono e cinque schede live.

## Redazione e fonti
I dati discografici rimandano a [DM Archives](https://archives.depechemode.com/). I profili citano le fonti accanto ai testi e distinguono i documenti dalle interpretazioni musicali. Progetto indipendente senza affiliazione con il gruppo.

## Fotografie
- [Bologna 2023](https://commons.wikimedia.org/wiki/File%3ADepeche_Mode_live_at_Stadio_Renato_Dall%27Ara%2C_Bologna_-_July_16th%2C_2023_%28215502%29.jpg) di Dennis Radaelli, CC BY-SA 4.0.
- [San Jose 2023](https://commons.wikimedia.org/wiki/File%3ADepeche_Mode_at_SAP_Center%2C_San_Jose%2C_CA_3_25_23_IMG_078_%2852841407635%29.jpg) di Stephen Kelly, CC BY 2.0.
- Hollywood 2013 di Dave e Budapest 2006 di Szörfdeszka.hu, CC BY-SA 4.0. File storici conservati per compatibilità, sostituiti nelle pagine da immagini HD.
Le versioni WebP sono ridimensionate e mantengono le rispettive licenze.

## Manutenzione
Aprire web/index.html o eseguire `python3 -m http.server 8000 --directory web`. I file HTML sono statici. Aggiornare anche web/search.js quando cambiano le schede. Netlify pubblica la directory web dal ramo main dopo i controlli automatici.

## Qualità del codice
Prima di ogni intervento applicare il [prompt master](AGENTS.md). Eseguire `python3 scripts/verify.py` e `node --check web/search.js && node --check web/gallery.js`. Un errore interrompe il nuovo deploy. Le verifiche visive, editoriali e dei collegamenti esterni restano separate.

## Edizione ampliata
- [Catalogo dei singoli](https://nerofrequenza101.netlify.app/singoli.html) con dati da [DM Archives](https://archives.depechemode.com/discography/singles/).
- [Galleria](https://nerofrequenza101.netlify.app/fotografie.html) con opere di MerleEllaPatsy (CC0), Brianhphoto (CC BY-SA 4.0) e Stephen Kelly (CC BY 2.0). I [crediti](web/crediti.html) riportano gli originali.
- Il menu “Siti ufficiali” e il piè di pagina collegano direttamente Depeche Mode, DM Archives e The 12″ Singles, anche senza JavaScript.
- Il marchio “segnale” (quadrato nero, anello chiaro e impulso rosso) è in web/logo.svg; da esso derivano web/favicon.ico (16, 32 e 48 px) e web/apple-touch-icon.png (180 px). Le immagini locali sono versionate insieme al sito. Per sincronizzare la produzione, integrare nel ramo main e controllare il commit pubblicato su Netlify.

Gli indirizzi precedenti `/siti.html` e `/siti` rimandano ai collegamenti ufficiali in fondo alla home tramite `web/_redirects`.

## Fotografia HD · 1981–2024
La galleria riunisce 46 fotografie locali con filtri per soggetto, navigazione tramite tastiera e comandi tattili. Le foto 41–46 documentano Hyde Park a Londra (Nir Nussbaum, CC BY-SA 2.5), Milano (nontelodiromai, CC BY 2.0), Denver (tre scatti di Julio Enriquez, CC BY 2.0) e Bologna (Dennis Radaelli, CC BY-SA 4.0). Gli originali da Wikimedia Commons sono stati convertiti in WebP senza ritaglio; solo lo scatto di Bologna è stato ridimensionato a 2560 px sul lato lungo. Le schede in web/crediti.html identificano la provenienza di ogni immagine. Le fotografie promozionali storiche sono classificate PD USA da Commons. I documenti di studio esterni includono fotografie consultabili presso Getty Images e filmati ufficiali dei Depeche Mode. Le due anteprime delle Vinegar Hill Sessions sono caricate da YouTube. Non sono incluse nel conteggio delle fotografie.

## Interfaccia fotografica
La copertina propone quattro scatti con avanzamento manuale. Le immagini integrali restano accessibili dalla galleria e dalle schede con i rispettivi crediti. Le inquadrature della home sono ritagli di visualizzazione CSS. I file fotografici originali del sito restano invariati. Il font Oswald Bold è servito localmente in formato WOFF con il sottoinsieme latino e [licenza SIL OFL](web/oswald-OFL.txt).

La testata condivisa in web/search.js raggruppa le voci HTML in Discografia e La band e mantiene i collegamenti originali quando JavaScript è disattivato. Eseguire anche `node --check web/gallery.js`. Provare le frecce della copertina, il menu da tastiera, la ricerca, i filtri nella galleria e il ritorno alla pagina dopo la chiusura del visualizzatore a 390 e 1440 pixel in entrambi i temi.
