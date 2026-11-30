# Sikkerhetsgjennomgang

**Dato:** 30.11.2026 · **Omfang:** hele V1-appen, kjørt lokalt · **Utført av:** Claude Code på oppdrag fra gruppen

## Metode

Gjennomgangen fulgte sjekklistene i fire skills fra biblioteket *Anthropic Cybersecurity Skills*:
- `testing-api-security-with-owasp-top-10`
- `performing-security-headers-audit`
- `testing-prompt-injection-in-rag-pipelines`
- `implementing-secret-scanning-with-gitleaks`

Skillene beskriver pentesting med verktøy som Burp, garak og gitleaks. Vi brukte dem i stedet som sjekklister: vi leste kildekoden, kjørte testene og gjorde målrettede kall mot appen vår, som kjørte lokalt.

## Resultat

| Område (OWASP) | Funn | Status |
| --- | --- | --- |
| **API1: Tilgang til andres objekter (BOLA/IDOR)** | Alle oppslag filtreres på kontoen (AD-2). 26 tester prøver å lese eller endre en annen kontos data og forventer 404. | OK |
| **API2: Autentisering** | Supabase Auth sjekker hvert token. Økter kan trekkes tilbake. Det er grenser på passordsjekk, tilbakestilling (60 s per adresse) og ny bekreftelseslenke (1 per minutt, 5 per døgn). | OK |
| **API3: Masseoppdatering** | Forespørslene bruker Pydantic-modeller med faste felt. Ukjente felt ignoreres og kan ikke skrive til databasen. Noen modeller kunne i tillegg avvist dem (`extra="forbid"`). | OK, lav risiko |
| **API4: Ressursbruk** | Filer maks 50 MB og 10 per prosjekt. Chat 50 meldinger og 25 bilder per dag. Chat-spørsmål har maks lengde. KI-jobber har et tak på samtidighet. | OK |
| **API8: Feilkonfigurasjon, sikkerhetsheadere** | **Manglet:** ingen CSP, ingen beskyttelse mot innramming (clickjacking), ingen `nosniff` og ingen `Referrer-Policy` utenfor mobilsiden. | **Rettet** |
| **Hemmeligheter** | Ingen API-nøkler funnet i Git-historikken. `.env` er ikke sporet. Nøkler leses som `SecretStr` og logges ikke. | OK |
| **Avhengigheter** | `npm audit`: 0 sårbarheter. Python-avhengighetene er låst i `uv.lock`, men ikke skannet (pip-audit er ikke installert). | Delvis |
| **LLM01: Prompt injection** | Alle åtte prompter sier at materialet er data, ikke instrukser. Svarene tvinges til JSON-skjema. Studentens materiale påvirker bare studentens eget innhold. | OK, restrisiko |
| **XSS via KI-svar** | Ingen `innerHTML` eller `dangerouslySetInnerHTML`. React escaper all tekst. | OK |
| **Personvern** | Personvernvarsel før første opplasting. KI-leverandør uten datalagring (zdr). Prosjekter og kontoen kan slettes, med filer. | OK |

## Rettet

`backend/app/main.py` setter nå disse headerne på alle svar:
- `Content-Security-Policy`: bare egne skript, Supabase for innlogging, bilder over https/`data:`/`blob:`, `frame-ancestors 'none'` og `object-src 'none'`.
- `X-Frame-Options: DENY`
- `X-Content-Type-Options: nosniff`
- `Referrer-Policy`: `no-referrer` på mobilsiden, ellers `strict-origin-when-cross-origin`.
- `Permissions-Policy`: kamera, mikrofon, posisjon og betaling skrudd av.

En test i `backend/tests/test_phone_upload.py` sjekker headerne. Vi kontrollerte også i nettleseren at innlogging, registrering, prosjektlisten og prosjektsiden virker med CSP på, uten feil i konsollen.

## Restrisiko og videre arbeid

- **Prompt injection kan ikke stoppes helt.** Et dokument med skjulte instrukser kan i verste fall gi et dårlig svar til studenten selv. Det når ikke andre brukere eller systemet.
- **Python-avhengighetene** bør skannes (`pip-audit`) før en eventuell publisering.
- **HSTS** er ikke satt, fordi appen kjører lokalt over http. Den må legges til ved publisering over https.
- **Supabase-grensene for innlogging** deles av alle som logger inn fra serverens ene IP-adresse (står i `deferred-work.md`).
