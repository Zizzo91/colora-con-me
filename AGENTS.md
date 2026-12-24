# Colora con me — istruzioni per agenti e manutenzione

Web app per bambini: creazione di contorni (disegno a mano o caricamento di immagini)
e colorazione con pennello + secchiello a riempimento. Vanilla HTML/CSS/JS, zero dipendenze,
PWA offline. Tutta l'app è in `index.html`. Stessa struttura e stesso approccio di `cars-puzzle`.

## File
- `index.html` — app completa (HTML + CSS + JS). Configurazione in cima allo `<script>`.
- `manifest.json` / `service-worker.js` — PWA installabile e offline (`CACHE = 'colora-v1'`).
- `assets/icons/` — icone PWA generate con `make_icons.py` (PIL, solo a tempo di sviluppo).
- `assets/disegni/` — disegni opzionali rilevati automaticamente dalla galleria.

## Architettura
Due canvas sovrapposti nello `#stage` (stesse dimensioni logiche `state.W × state.H`,
rappresentate in CSS da `layout()` mantenendo il rapporto d'aspetto):
- `#colorLayer` (sotto): sfondo bianco + colori del bambino.
- `#lineLayer` (sopra, `pointer-events: none`): contorni neri con sfondo trasparente.
  Stare sopra garantisce che i colori non coprano mai le linee, anche con il pennello.

Coordinate con Pointer Events (`eventPos`): funzionano identicamente per touch, penna e mouse.
`touch-action: none` sullo `#stage` impedisce scroll/zoom mentre si disegna.

## Strumenti principali
- **Pennello**: `strokeSegment` con curve quadratiche punto-medio per tratti fluidi; `dot` per
  il primo punto. Colori: `BRUSH_SIZES = [14, 34, 64]`. Gomma del bambino = bianco opaco
  sul `colorLayer`. Contorni: `LINE_SIZES = [5, 11, 20]`, gomma = `destination-out`.
- **Secchiello** (`bucketFill`): costruisce una maschera di barriere dall'alpha delle linee
  (con dilatazione di 2 px per sigillare antialiasature e piccole imperfezioni dei tratti a mano),
  poi BFS a 4 vicini su tutta la zona connessa, ignorando il colore già presente (così si può
  ricolorare un'area anche dopo il pennello). Se il tocco cade su una linea, cerca la prima zona
  libera entro 12 px. Scrive solo sul `colorLayer`.
- **Caricamento immagine** (`useImage` / `applyWhiten`): riduce a max 1400 px, adatta `W/H`
  all'immagine e, se attivo, converte i pixel chiari in trasparenza e i rimanenti in inchiostro
  scuro (`threshold` regolabile 190–252, default 235). `sourceImage` permette di riapplicare.
- **Caricamento da URL** (`loadFromUrl` / `normalizeUrl`): campo in modalità Disegna (o link
  trascinato sulla pagina). Prova prima `loadImg(url, true)` con `crossOrigin='anonymous'`;
  se fallisce, ricade su `loadImg(url, false)` e marca `state.tainted = true` tramite `isTainted()`.
  In modalità tainted: niente `applyWhiten`, `bucketFill`, esportazione PNG né copia in galleria;
  pennello, cronologia (via `snapshot.taintedSrc`) e autosave (via `STATE_KEY.taintedSrc`)
  restano funzionanti. Con CORS ok, l'immagine elaborata viene salvata in galleria e l'URL
  in `colora_urls_v1` (max 8), mostrato sia come chip sia nella sezione «Link usati di recente».
- **Galleria**: `PRESETS` (6 disegni generati in codice nello spazio 900×1200),
  `assets/disegni/` (probe `manifest.json` oppure `1.png`…`12.svg`), e disegni salvati
  in `localStorage` (`colora_gallery_v1`, max 24, immagini downscalate a 1000 px + thumb 180 px).

## Stato e persistenza
- `colora_state_v1` in `localStorage`: snapshot di entrambi i layer (max 700 px) salvati
  con debounce 700 ms; ripristino all'avvio con `restore()`.
- `colora_gallery_v1`: galleria personale.
- `colora_urls_v1`: cronologia degli URL immagine usati (max 8).
- Cronologia `undo`/`redo` in memoria (max 25 snapshot PNG dataURL di entrambi i layer,
  con `taintedSrc` di fallback per le immagini cross-origin senza CORS).
- Blocco modalità bambino: solo di sessione (non persistito), sblocco con pressione prolungata 1,6 s.

## Pubblicazione
Source = `main` / root su GitHub Pages. Dopo aver aggiunto file in `assets/disegni/`, fare hard
refresh (⌘⇧R) o incrementare `CACHE` in `service-worker.js`. I 404 dei probe sono normali.

## Debug in console
`window.COLORA = { state, PRESETS, loadPreset, loadFromUrl, undo, redo, bucketFill }`
es. `COLORA.loadPreset(COLORA.PRESETS[0])` oppure `COLORA.loadFromUrl('https://.../disegno.png')`.
