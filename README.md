# Alastor · Registro del personaggio (PWA)

App personale di tracciamento per Alastor, drow Warlock/Stregone (D&D 5e), installabile su smartphone come PWA.

## Installazione

Apri `https://animamara.github.io/alastor-pwa/` (dopo aver attivato GitHub Pages sul repo).

- **Android (Chrome):** menu ⋮ → «Installa app».
- **iPhone/iPad (Safari):** Condividi → «Aggiungi alla schermata Home».

Dopo il primo caricamento l'app funziona anche offline.

## Dati

I dati restano nel browser del dispositivo (localStorage) e non si sincronizzano tra dispositivi. Per spostarli usa l'export/import JSON nella sezione Dati. Il salvataggio cloud esiste solo nella versione artifact di claude.ai.

## Contenuto del repo

- `index.html`: l'app (file unico, generato da `Alastor_tracker.html`)
- `manifest.webmanifest`, `sw.js`, `icons/`: parti PWA

## Aggiornare l'app

L'app si sviluppa nel progetto; per ogni nuova versione si rigenera `index.html` con `build_pwa.py` e lo si carica qui. Il service worker scarica la versione nuova alla prima apertura online.
