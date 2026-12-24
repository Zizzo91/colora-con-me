# Colora con me 🎨

Web app per colorare i disegni con il dito (telefono/tablet) o con il mouse (PC/Mac).
Papà/mamma può **disegnare i contorni a mano** oppure **caricare un disegno bianco e nero**;
il bambino sceglie il colore dalla tavolozza e colora con pennello o **secchiello magico**
(riempie una zona senza uscire dalle linee nere).

Vanilla HTML/CSS/JS, zero dipendenze, PWA installabile e offline. Come `cars-puzzle`:
apri `index.html` oppure pubblica il repository su GitHub Pages (`main` / root).

## Come si usa

### 🖍️ Modalità Colora (bambino)
- Tocca un colore nella tavolozza (o 🌈 per un colore personalizzato).
- **🖌️ Pennello**: colora a tratti liberi, con 3 spessori.
- **🪣 Secchiello**: tocca una zona chiusa e si riempie di colore, senza coprire i contorni neri.
- **🧽 Gomma**, **↩️ Annulla**, **↪️ Ripeti**, **🧹 Pulisci** (cancella solo i colori), **💾 Salva** (PNG).
- **🔒** in alto a destra attiva la modalità bambino: nasconde gli strumenti da genitore.
  Per sbloccare, tieni premuto 🔒 per ~2 secondi.
- Il lavoro viene salvato automaticamente sul dispositivo.

### ✏️ Modalità Disegna (genitore)
- **✏️ Penna nera** con 3 spessori e **🧽 Gomma** per disegnare i contorni direttamente sullo schermo.
- **💾 Salva in galleria**: salva i contorni attuali per riutilizzarli quando vuoi.
- **🗑️ Foglio vuoto**: ricomincia da un foglio bianco 3:4.
- **🖼️ Galleria**: si apre con il pulsante in alto a destra. In cima ci sono **📥 Carica immagine**
  e **🔗 Da URL**, le opzioni sul bianco e la sincronizzazione tra dispositivi; sotto trovi
  i disegni pronti (macchina, gattino, casetta, fiore, razzo, dinosauro), eventuali file in
  `assets/disegni/`, i tuoi disegni salvati e i link recenti.
  - **📥 Carica immagine** (o trascina un file sullo schermo): carica un disegno dal telefono/PC.
    Il bianco viene reso trasparente automaticamente, così i colori del bambino si vedono sotto
    e i contorni restano sempre neri in primo piano.
    - **Rendi trasparente il bianco** / **Soglia**: regola la conversione; se l'immagine ha già
      uno sfondo trasparente, disattiva l'opzione. Dopo un caricamento puoi premere **Riapplica**.
  - **🔗 Da URL**: incolla il link diretto a un'immagine (oppure trascina il link sullo schermo)
    e salvala in galleria, senza scaricarla. Il link resta nei **Link usati di recente** (fino a 40),
    quindi non devi reinserirlo ogni volta.
    - Funziona al meglio se il sito che ospita l'immagine consente l'accesso cross-origin (CORS),
      come `raw.githubusercontent.com`, Wikimedia o molti CDN: in quel caso hai pennello,
      secchiello, rimozione del bianco ed esportazione PNG.
    - Se il sito blocca CORS, l'immagine viene comunque mostrata e si può colorare **a pennello**;
      secchiello e salvataggio PNG richiedono di scaricare l'immagine e caricarla come file.

## Stessa galleria su telefono e PC ☁️
I link e i disegni sono salvati sul dispositivo; per averli **automaticamente identici su tutti i
dispositivi** si usa il file `gallery-sync.json` del repository come archivio condiviso:

1. Nella galleria premi **⚙️ Sincronizza** e crea una
   [chiave GitHub](https://github.com/settings/personal-access-tokens/new) con accesso
   **solo al repository `colora-con-me`** e permesso **Contents: Read and write**.
2. Incolla la chiave e premi **Attiva** su ogni dispositivo: la chiave resta solo in quel browser
   (puoi revocarla quando vuoi da GitHub). Da quel momento link e immagini aggiunti su un
   dispositivo compaiono sugli altri. I link occupano pochissimo; le immagini vengono ridotte
   e limitate a ~700 KB totali per rispettare i limiti dell'API GitHub.
3. In alternativa, senza chiave, premi **🔗 Copia link galleria** e apri il link copiato
   sull'altro dispositivo: importa subito tutti i link salvati.

## Aggiungere disegni al repository (visibili su tutti i dispositivi)
Metti i file in `assets/disegni/` come `1.png`, `2.png`, ... oppure con un `manifest.json`
con l'elenco dei nomi. Dettagli in [`assets/disegni/README.md`](assets/disegni/README.md).

## Pubblicare su GitHub Pages
1. Crea un repository (es. `colora-con-me`) e carica questa cartella.
2. Imposta **Settings → Pages → Build and deployment → Source: `main` / root**.
3. Il service worker è registrato con `scope: './'`, quindi funziona anche in una sottocartella
   (`https://<utente>.github.io/<repo>/`). Installabile da Chrome/Safari e utilizzabile offline.

## Struttura
```
index.html          # intera app (HTML + CSS + JS)
gallery-sync.json   # archivio condiviso dei link/immagini della galleria
manifest.json       # PWA
service-worker.js   # cache offline
make_icons.py       # script usato per generare le icone (non serve all'app)
assets/icons/       # icone PWA
assets/disegni/     # disegni opzionali da aggiungere al repository
```
