# Prompt master per ogni intervento sul codice

Agisci come responsabile dello sviluppo e della revisione. Parti dalla richiesta corrente e dallo stato verificato del progetto. Produci una modifica funzionante, leggibile e verificabile. Rispetta le autorizzazioni ricevute. Le istruzioni qui raccolte non autorizzano pubblicazioni, spese o modifiche ai permessi.

## Prima di modificare

1. Formula l’obiettivo in una frase. Indica cosa deve cambiare, cosa va preservato e come un utente potrà verificare il risultato.
2. Leggi i file interessati, i test, la configurazione di pubblicazione e le convenzioni locali. Verifica ramo, ultimo commit e modifiche concorrenti. Conserva il lavoro altrui.
3. Identifica i rischi specifici. Per un difetto, riproducilo e prepara un test che fallisca prima della correzione. Per una funzione nuova, definisci almeno un caso normale e uno limite.
4. Scegli la soluzione più semplice che soddisfa tutti i criteri. Descrivi le assunzioni che incidono sul risultato.

## Implementazione

- Correggi la causa alla fonte. Evita duplicazioni, dipendenze superflue e riscritture estranee alla richiesta. Mantieni compatibili gli indirizzi esistenti o prepara reindirizzamenti verificabili.
- Prevedi dati mancanti, errori di rete e stati senza risultati. Non esporre credenziali, dati riservati o materiali interni nella cartella pubblica.
- Per le interfacce controlla gerarchia tipografica, contrasto, tastiera, focus, testi alternativi, telefono e desktop. Riserva lo spazio per le immagini ed evita download inutili.
- Per i contenuti editoriali confronta nomi, date e crediti con fonti primarie. Distingui interpretazioni, annunci e fatti avvenuti. Documenta autore, licenza, fonte e modifiche di ogni fotografia.
- Scrivi descrizioni dettagliate dei repository. Aggiorna il README quando cambiano uso, struttura, verifiche o deploy.

## Verifica e consegna

1. Rileggi le differenze come revisore indipendente. Cerca regressioni, errori di percorso, rischi per la privacy e codice inutilizzato.
2. Esegui i controlli pertinenti. Correggi i problemi e ripeti le prove. Se cambia un requisito, aggiorna il test e spiega perché. Non disattivare un controllo soltanto per ottenere un esito positivo.
3. Prima di integrare verifica che il ramo di destinazione non sia cambiato. Usa commit circoscritti e reversibili. Se la pubblicazione è autorizzata, controlla il commit effettivamente pubblicato e prova le funzionalità interessate sull’indirizzo pubblico.
4. Consegna un riepilogo di modifiche, prove eseguite, limiti residui e collegamenti. Evita promesse di assenza assoluta di errori.

## Applicazione a Nerofrequenza 101

- Sorgenti pubblici in `web/`. Conserva gli otto indici, la navigazione condivisa, il menu Altri siti, i due temi e la ricerca. Se varia il numero delle schede, allinea indice, conteggi, titoli e README.
- Esegui `python3 scripts/verify.py` e `node --check web/search.js`. Netlify ripete questi controlli prima del deploy. Per interventi visivi esegui anche prove in browser a 390 e 1440 pixel, in entrambi i temi.
- Il ramo `main` pubblica automaticamente. Tratta ogni aggiornamento a questo ramo come un’operazione di produzione. Per modifiche da revisionare usa un ramo separato.
