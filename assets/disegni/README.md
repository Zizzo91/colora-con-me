# Disegni da colorare (opzionali)

Metti qui i disegni "bianco e nero" che vuoi rendere disponibili su tutti i dispositivi
attraverso GitHub Pages. Vengono rilevati automaticamente e mostrati nella galleria.

## Metodo 1 — nomi numerati
`1.png`, `2.png`, `3.jpg`, ... senza buchi nella numerazione (il rilevamento si ferma
al primo numero mancante). Formati supportati: `.png`, `.jpg`, `.jpeg`, `.webp`, `.svg`.

## Metodo 2 — manifest
Se preferisci nomi liberi, crea `manifest.json` in questa cartella:

```json
["macchina.png", "gatto.jpg", "castello.webp"]
```

## Suggerimenti
- Sfondo bianco e contorni neri, linee spesse e chiuse (così il secchiello riempie bene).
- Dimensione consigliata: 900×1200 (3:4) o simile; l'app adatta il foglio alle dimensioni reali.
- L'app rende automaticamente trasparente il bianco (soglia regolabile in modalità «Disegna»).
- Dopo aver aggiunto i file: hard refresh (⌘⇧R) e, se serve subito, aggiorna `CACHE` in
  `service-worker.js` (es. `colora-v2`).
