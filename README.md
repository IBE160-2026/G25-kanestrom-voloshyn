# G25 — 🔍🥸Sherlock and Watson🕵🏻👣👣

Gruppeprosjekt i **IBE160 Programmering med KI** ved Høgskolen i Molde, høsten 2026 (15 studiepoeng).

Repoet inneholder gruppens applikasjon og dokumentasjon av utvikling, testing og kvalitetssikring med KI.

## Om appen

**AI Study Buddy** er en webapp der studenter laster opp eget studiemateriale (PDF, PowerPoint, Word, tekst og bilder av håndskrevne notater) og øver på det:

- **Quiz** fra valgte emner, med umiddelbar tilbakemelding og kildehenvisning
- **Treningskort** og **sammendrag** av en fil eller ett emne
- **Chat** som svarer ut fra materialet og viser kilden, eller sier fra når svaret ikke står der
- **Repetisjon av feil**: feil svar i quizen blir til nye øvingsspørsmål til feilen er ryddet
- **Prosjekter** og **historikk** som lagres, opplasting fra mobilen via QR-kode, arkivering og sletting, og norsk og engelsk grensesnitt

Appen er en webapp som kjøres lokalt i en Docker-container og brukes i nettleseren. Den er ikke publisert på nett (det er ikke et krav i emnet).

## Medlemmer

- Cristoffer Mathias Kanestrøm
- Ihor Voloshyn

## Kjør lokalt

Appen kjører helt lokalt i mock-modus, uten API-nøkkel og uten betalte kall.

### Forutsetninger

- Docker Desktop (kjørende)
- Node.js ≥ 22.22.2 (for Supabase CLI via `npx`)
- [uv](https://docs.astral.sh/uv/) (bare for utvikling og tester; Python 3.14 hentes av uv)

### Starte appen (sensor)

1. Kopier miljøfila: `cp .env.example .env`
2. Installer den låste Supabase CLI-en: `npm install`
3. Start lokal Supabase: `npx supabase start`
4. Kopier de to nøklene fra utskriften inn i `.env` (`npx supabase status` viser dem igjen): `SUPABASE_PUBLISHABLE_KEY` og `SUPABASE_SECRET_KEY`. URL-ene kan stå tomme; standardverdiene peker på lokal Supabase, og `docker-compose.yml` setter containerens egne adresser (`host.docker.internal`).
5. Kjør migreringene: `npx supabase db reset`
6. Start appen: `docker compose up --build`
7. Åpne <http://localhost:8000>

Har du allerede kjørt Supabase fra en eldre versjon av repoet, start den på nytt etter `git pull` (`npx supabase stop && npx supabase start`), slik at Mailpit tar imot e-post på SMTP-port 54325, og kjør `npx supabase db reset` for nye migreringer.

Opprett en konto på <http://localhost:8000/signup> (fornavn, e-post og et passord på minst 8 tegn); du havner da på Prosjekter-siden. Lenken «Opprett konto» på startsiden går dit.

Etter at kontoen er opprettet, sender appen en e-post med en bekreftelseslenke som gjelder i 24 timer. Lokalt havner den i Mailpit på <http://localhost:54324>; åpne lenken der for å bekrefte e-postadressen. Du kan bruke appen uten å bekrefte; bekreftelsen trengs bare for å koble til en Google-konto.

Har du glemt passordet, velg «Forgot password?» («Glemt passordet?» på norsk) på innloggingssiden. E-posten med lenken for å velge nytt passord havner også i Mailpit. Lenken gjelder i 1 time og bare én gang, og en ny lenke erstatter de eldre. Etter at du har lagret det nye passordet, blir du logget ut på alle andre enheter. En konto som bare logger inn med Google, får den samme meldingen om at lenken er sendt, men ingen e-post.

`LLM_MODE` kan stå tom: i utvikling uten nøkkel blir den `mock`. SMTP-verdiene i `.env` kan stå tomme lokalt; standardverdiene sender til Mailpit. Google-innlogging er skjult til `SUPABASE_AUTH_EXTERNAL_GOOGLE_ENABLED=true` og begge Google-verdiene er satt.

### API-nøkler

Alle nøkler legges i `.env`, som aldri committes. `.env.example` viser alle variablene.

| Nøkkel | Trengs for | Påkrevd? | Hvor du får den |
| --- | --- | --- | --- |
| `SUPABASE_PUBLISHABLE_KEY`, `SUPABASE_SECRET_KEY` | Innlogging, database og fillagring | **Ja** | Skrives ut av `npx supabase start` (lokal Supabase, gratis) |
| `OPENROUTER_API_KEY` + `LLM_TEXT_MODEL` + `LLM_VISION_MODEL` | Ekte KI i stedet for testmodus | Nei | [openrouter.ai](https://openrouter.ai/) → Keys. Koster penger per kall |
| `SUPABASE_AUTH_EXTERNAL_GOOGLE_CLIENT_ID`, `SUPABASE_AUTH_EXTERNAL_GOOGLE_SECRET` | «Logg inn med Google» | Nei | Google Cloud Console → OAuth-klient |
| `SMTP_*` | E-post via en ekte e-posttjeneste | Nei | Lokalt fanger Mailpit all e-post uten oppsett |

**Uten noen valgfrie nøkler** kjører hele appen i testmodus (`LLM_MODE=mock`): quiz, treningskort, sammendrag, chat og bildelesing gir ferdige svar fra `backend/app/llm/fixtures.py`, uten nettverkskall og uten kostnad.

### Ekte KI (valgfritt)

Sett i `.env` og start appen på nytt:

```sh
LLM_MODE=live
OPENROUTER_API_KEY=<din nøkkel>
LLM_TEXT_MODEL=openai/gpt-4o-mini
LLM_VISION_MODEL=openai/gpt-4o-mini
```

Modellene må støtte strukturert utdata (JSON schema) og være tilgjengelige med «zero data retention» hos OpenRouter, slik at materialet ikke lagres hos leverandøren. Vi har testet med `openai/gpt-4o-mini` for både tekst og bilder. Daglige grenser (50 chatmeldinger og 25 bilder per konto) holder kostnaden nede.

### Google-innlogging (valgfritt)

1. Lag en OAuth-klient av typen «Web application» i Google Cloud Console.
2. Legg til `http://127.0.0.1:54321/auth/v1/callback` som «Authorized redirect URI».
3. Sett i `.env`: `SUPABASE_AUTH_EXTERNAL_GOOGLE_ENABLED=true` og de to Google-verdiene.
4. Start Supabase på nytt (`npx supabase stop && npx supabase start`) og appen.

### Feilsøking

- **Supabase starter ikke, eller databasen svarer ikke på port 54322 (Windows):** Windows kan reservere et portområde som Supabase bruker. Sjekk med `netsh interface ipv4 show excludedportrange protocol=tcp`. Løsning: kjør `net stop winnat` og `net start winnat` i PowerShell som administrator, og start Supabase på nytt.
- **Supabase CLI:** bruk versjonen som `npm install` henter (låst til 2.122.0). Versjon 3.x endrer hvordan migreringer kjøres.
- **Frontend-testene feiler fra Git Bash på Windows** («failed to find the runner»): kjør `npm test` fra PowerShell.

### Mobil på lokalnettet (opplasting fra telefon)

QR-koden for opplasting fra telefon (FR-21) peker på `APP_PUBLIC_URL`. Standardverdien er `http://localhost:8000`, og på telefonen betyr «localhost» telefonen selv. For å demonstrere med en ekte telefon må appen derfor nås på datamaskinens adresse i lokalnettet:

1. Koble datamaskinen og telefonen til samme Wi-Fi. Gjestenett og skolenett som skiller enhetene fra hverandre virker ikke; bruk da en mobil hotspot.
2. Finn datamaskinens IPv4-adresse i Wi-Fi-nettet: `ipconfig` på Windows (linjen «IPv4 Address» under Wi-Fi-adapteren, for eksempel `192.168.10.109`), `ipconfig getifaddr en0` på macOS. Ignorer adresser fra Docker, WSL og VPN (ofte `172.x` eller `100.x`).
3. Sett adressen i `.env`:
   ```sh
   APP_PUBLIC_URL=http://192.168.10.109:8000
   SUPABASE_PUBLIC_URL=http://192.168.10.109:54321
   ```
   `APP_PUBLIC_URL` er det QR-koden og e-postlenkene peker på. `SUPABASE_PUBLIC_URL` trengs bare hvis noen skal logge inn fra telefonen eller en annen maskin; selve opplastingssiden på telefonen bruker ikke innlogging.
4. Start appen på nytt slik at `.env` leses: `docker compose up --build`. Datamaskinen kan fortsatt bruke <http://localhost:8000>.
5. Sjekk fra telefonens nettleser at <http://192.168.10.109:8000> (med din adresse) viser innloggingssiden. Gjør den ikke det:
   - Windows: Wi-Fi-nettet må være satt som **Privat** nettverk (Innstillinger → Nettverk og Internett → Wi-Fi → nettverket). Docker Desktop legger selv inn brannmurregler for portene sine.
   - Adressen kan ha endret seg etter omstart av ruteren; sjekk `ipconfig` på nytt og oppdater `.env`.

Bare for Google-innlogging fra en annen enhet: legg i tillegg `http://<adresse>:8000/auth/callback` til `additional_redirect_urls` i `supabase/config.toml`, og start Supabase på nytt (`npx supabase stop && npx supabase start`). Ikke commit den lokale adressen.

I utviklingsmodus (uvicorn og Vite hver for seg) lytter begge bare på maskinen selv. Start dem med `uv run uvicorn app.main:app --reload --host 0.0.0.0` og `npm run dev -- --host`, og bruk Vite-porten i `APP_PUBLIC_URL` (`http://<adresse>:5173`).

Når demoen er ferdig, tøm `APP_PUBLIC_URL` og `SUPABASE_PUBLIC_URL` i `.env` igjen, ellers peker e-postlenkene på en adresse som kan være borte neste gang.

### Utvikling

Backend og frontend kjøres hver for seg; Vite videresender `/api` til uvicorn. Samme `.env` brukes som for Docker.

```sh
# Backend (http://localhost:8000), én worker
cd backend
uv run uvicorn app.main:app --reload

# Frontend (http://localhost:5173), i en annen terminal
cd frontend
npm install
npm run dev
```

### Tester

Med lokal Supabase kjørende:

```sh
cd backend
uv run pytest
```

Testene kjører alltid med `LLM_MODE=mock` og trenger ingen nøkkel.

Frontend-testene (Vitest i jsdom) trenger verken backend, Supabase eller nettverk:

```sh
cd frontend
npm test
```

## KI i utviklingen og kvalitetssikring

Appen er utviklet med Claude Code og BMAD-metoden (v6). Gruppen tok rollen som kunde og beslutningstaker, mens KI-agenter tok rollene som analytiker, produktsjef, UX-designer, arkitekt, utvikler og kvalitetssikrer.

| Hva | Hvor |
| --- | --- |
| Planlegging: product brief, PRD, UX og arkitektur | `_bmad-output/planning-artifacts/` |
| Beslutninger og hvem som tok dem | `.memlog.md` i hver mappe over |
| Epics, stories og sprintstatus | `_bmad-output/planning-artifacts/epics.md`, `_bmad-output/implementation-artifacts/sprint-status.yaml` |
| Spec for hver story, med akseptkriterier og kodegjennomgang | `_bmad-output/implementation-artifacts/spec-*.md` (seksjonen «Review Triage Log») |
| Sesjonslogger: oppgave, plan, resultat og åpne punkter for hver arbeidsøkt | `.logs/crikan01/`, `.logs/ihvol100/` |
| Regler for KI-agentene i repoet | `AGENTS.md` |

**Slik ble koden kvalitetssikret:**

1. Hver story startet med en spec som en av oss godkjente før koding.
2. Koden ble skrevet med tester: pytest mot ekte lokal Supabase (backend) og Vitest (frontend). Alle KI-kall testes i mock-modus.
3. Tre uavhengige reviewer-agenter gikk gjennom hver endring (feil, kanttilfeller og utestet oppførsel). Hvert funn er logget med vurdering og utfall i specen: rundt 750 funn i 38 specs, hvorav omtrent 355 ble rettet.
4. Vi testet manuelt i nettleseren underveis. Stories ble merget fra en `feature/`-gren til `main` først når testene var grønne og kodegjennomgangen var behandlet.
5. Hver commit laget med KI er merket `Co-Authored-By: Claude`.


**Sikkerhet:** en sikkerhetsgjennomgang etter OWASP API Top 10 ligger i [docs/sikkerhetsgjennomgang.md](docs/sikkerhetsgjennomgang.md).
