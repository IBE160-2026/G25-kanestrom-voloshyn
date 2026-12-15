# Brief, PRD og README à jour med V1

## 2026-12-15 kl. 12:22 — Ihvol100

### Oppgave
Sjekke om PRD, README og brief stemmer med appen slik den er bygget, og rette avvikene. Ihor godkjente endringene i dokumentene som er merket `status: final`.

### Plan
- Sammenlignet README-påstandene med koden og konfigurasjonen: versjoner, porter, grenser, levetid på lenker, mock-modus og tallene fra kodegjennomgangen.
- Sammenlignet FR-ene i PRD som Epic 4 og 5 berører (FR-8, FR-13 til FR-16, FR-25, FR-26, FR-29, FR-30) med det som er bygget.
- Leste briefen mot V1-omfanget i PRD §7.1.

### Resultat
- Commit `d9586db` på `docs/brief-prd-readme-sync`. Den er ikke merget eller pushet.
- **Brief:** ny merknad nederst i Scope om at PRD-oppdateringen 2026-10-14 utvidet V1, og at PRD §7.1 definerer V1. Memlog-oppføring lagt til.
- **PRD:**
  - FR-25: et halvferdig treningskortsett kan fortsettes til det avsluttes (AD-27).
  - FR-25: samtaler uten meldinger vises ikke i History.
  - FR-8: endret tilsvarende.
  - `updated: 2026-12-15`, memlog-oppføring, fortsatt 30 FR-er.
- **README:** punkt 4 påsto manuell nettlesertest før hver merge. Det stemte ikke med de åpne punktene i loggen, og er omskrevet.
- **Stemmer allerede:** resten av README (kommandoer, versjoner, grenser og tallene: 756 funn i 38 specs) og resten av PRD.

### Åpne punkter
- Cristoffer orienteres om endringene i PRD og brief; det er godkjent av Ihor alene.
- To mangler i koden mot PRD: History kan ikke nås uten en Ready-fil (FR-8), og avbryt etter «Gjør det igjen» eller en gjenopptatt jobb mister temavalgene (FR-26). Begge står i deferred-work.md.
