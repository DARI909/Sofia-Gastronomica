# Sofia Gastronomica

La cultura della materia.

PWA statica senza dipendenze esterne. Per provarla in locale, avviare `python3 -m http.server 8000` dalla radice e aprire http://localhost:8000. Dopo una prima visita e l’attivazione del service worker, l’app è disponibile offline.

## Contenuti

Il catalogo in `catalogo.js` riserva gli identificatori da 1 a 300. Ogni lezione pubblicata include sezioni, quiz con spiegazioni e un copy di massimo 2.000 caratteri. I progressi si salvano sul dispositivo e possono essere esportati dal profilo.

L’osservatorio pubblica al massimo una scheda inedita al giorno, attingendo a una coda redazionale finita in `scripts/osservatorio.py`. Il programma controlla il dominio e un riferimento testuale prima di aggiungere la scheda. L’archivio rimane disponibile all’esaurimento della coda. La verifica del contenuto editoriale avviene quando si prepara una nuova scheda.

## Pubblicazione

In GitHub, aprire Settings → Pages e scegliere GitHub Actions come Source. Il workflow pubblica a ogni push su main e aggiorna l’osservatorio con una pianificazione quotidiana. Si può avviare anche da Actions.
