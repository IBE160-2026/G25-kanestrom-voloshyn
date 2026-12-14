# Refleksjonsrapport

## 2026-11-30 kl. 19:00 — crikan01

### Oppgave
Svare på om appen må være et installerbart program, finne kravene til refleksjonsrapporten i Canvas, og skrive et første utkast.

### Plan
- Lese IBE160 i Canvas via nettleseren: kunngjøringer, moduler og emnebeskrivelse.
- Skrive utkastet etter malen `reflection-report-template.md` (Moduler › Refleksjonsrapport). Kildene er sesjonsloggene, beslutningsloggene, Git-historikken, review-loggene i specene og Bårds tilbakemeldinger.

### Resultat
- **Program eller nettleser:** Bårds kunngjøring 19.11 sier at publisering ikke er et krav og at det er nok at appen kjører lokalt. README.md må beskrive hvordan appen kjøres og hvilke API-nøkler den trenger. Nettleserappen er altså grei.
- **Refleksjonsrapporten:** én felles rapport for gruppen («gruppevis besvarelse»). Den teller 30 % (prosjektkoden 70 %), skal være 3000–5000 ord, og del 7.4 er en personlig refleksjon fra hvert medlem. Fristen fant jeg ikke i Canvas.
- **Utkastet:** `docs/refleksjonsrapport.md` (daf5fdb, grenen `docs/refleksjonsrapport`), rundt 3 900 ord. Del 7.4 står tom for Cristoffer og Ihor. Malen fra Canvas er ikke lagt i repoet, siden det er kursmateriell.

### Åpne punkter
- Spør Bård på Teams om fristen for refleksjonsrapporten.
- Cristoffer og Ihor leser gjennom utkastet, retter og skriver hver sin personlige refleksjon (7.4).
- Sjekk at README.md beskriver kjøring og API-nøkler (OpenRouter, Supabase, Google), som Bård krever.

**Tillegg 2026-12-11:** Bård har bekreftet at fristen er 15. desember. Refleksjonsrapporten leveres som .md i WISEflow, og repoet tagges automatisk samme dag. Rapporten skal være skrevet med egne ord. Bård lager egne API-nøkler og følger README.

## 2026-12-12 kl. 01:40 — crikan01

### Oppgave
Skrive refleksjonsrapporten om med egne ord, slik Bård krever. Claude intervjuet Cristoffer del for del, og svarene (ofte diktert) ble satt inn med hans formuleringer, bare med språket rettet.

### Plan
- Spørsmål per del (2.2, 3, 4, 5, 6, 7). Svarene settes inn som «vi/oss» for gruppen, «jeg» der det bare gjelder Cristoffer, og Ihor omtales i tredje person.
- KI-tekst som ikke er hans egen, kortes ned for å holde rapporten innenfor 3000–5000 ord.

### Resultat
- Grenen `docs/refleksjonsrapport-egne-ord`, ikke merget: db998f2, 8f8a17a, 9763fc8, 3ef5166, d3f4f17, 12c7baa, ad8d1e7, a1695e7, 34eada8.
- Skrevet om med Cristoffers ord: 2.2, 3.1–3.3, 4.1–4.3 (deler av 4.2), 5, 6, 7.1–7.3 og Cristoffers del av 7.4. Student-ID-en hans er lagt inn.
- 2.4 og 4.4 er kortet ned. 2.1, 2.3 og 4.2 «Kvalitet og pålitelighet» og «Kreativitet» er godkjent av Cristoffer som de står.
- Rapporten er på rundt 5 110 ord, med UTKAST-boksen og Ihors plassholder medregnet.

### Åpne punkter
- Be Ihor om student-ID/e-post og hans personlige refleksjon (7.4).
- Før innlevering: fyll inn dato, fjern UTKAST-boksen, og kutt til ≤ 5000 ord etter at Ihors tekst er inne.
- Merge `docs/refleksjonsrapport-egne-ord` til main og push før 15.12, og lever rapporten som .md i WISEflow.

## 2026-12-14 kl. 00:10 — crikan01

### Oppgave
Rette språket i Cristoffers egne endringer i rapporten, synke commiten hans til klasserepoet og merge rapporten til main.

### Plan
- Språkretting uten å endre innholdet. Commit og push gjorde Cristoffer selv.
- `origin` pekte på en fork (`crikan01/G25-kanestrom-voloshyn`), med klasserepoet som `upstream`. Det er satt tilbake til klasserepoet, og `upstream` er fjernet.

### Resultat
- Cristoffers commit 73c25a6 er pushet til klasserepoet og forken.
- `docs/refleksjonsrapport-egne-ord` er merget til main (74f22c7) og pushet til IBE160-2026.
- Faktaretting: modellen er GPT-4o mini, ikke gpt-4.5. Setningen om at KI hjalp med rapporten er bevisst utelatt.
- Rapporten er på rundt 5 070 ord, uten Ihors 7.4.

### Åpne punkter
- Ihors student-ID og 7.4 mangler fortsatt (se issues.md). Meldingen til ham er gitt til Cristoffer.

## 2026-12-14 kl. 00:43 — crikan01

### Oppgave
Sjekke rapporten mot malen fra Canvas og rette det som manglet.

### Plan
- Sammenligne seksjon for seksjon med malen, og spørre etter Cristoffers ord der innhold mangler.

### Resultat
- Lagt inn: Ordantall-linja, en henvisning til promptene i `.logs/` (2.4), to språkrettinger (df08b79) og copyright i 5.1 (1073047, Cristoffer godkjente et eksempel med «copyright» i stedet for «åndsverk»).
- Grenen `docs/refleksjonsrapport-mal` er merget til main (c021a11) og pushet.
- Rapporten er på rundt 5 210 ord uten Ihors 7.4.

### Åpne punkter
- Svar fra malen som ikke er besvart: 5.2 (følger av å ikke være åpen), 5.4 (roller og karriere) og 6.1 (debugging av KI-kode).
- Skjermbilder i vedlegget, eller fjern plassholderlinja.
- Kutt til ≤ 5000 ord og fyll inn ordantall og dato.

## 2026-12-14 kl. 18:39 — crikan01

### Oppgave
Gjøre rapporten ferdig etter Ihors del (fa59a65), svare på resten av malens spørsmål, og finne ut om mock-testen som sensor skal kjøre, er gjort.

### Plan
- Rette og korte ned rapporten uten å røre innholdet i 7.4.
- Kjøre README-oppskriften fra en ren klone av main, med eget project_id så den lokale databasen ikke blir berørt.

### Resultat
- Rapporten (2cbe8ac, grenen `docs/refleksjonsrapport-ferdig`, ikke merget): svar lagt inn i 5.2, 5.4, 5.5, 6.1 og 7.3, formulert av Claude og ikke av gruppen. Dobbelt navn og plassholderen for skjermbilder er fjernet (valgfritt i malen). Påstanden om at alle prompter ligger i loggene var feil og er rettet. Sikkerhetstabellen er blitt en kort liste.
- Ingen spor i Ihors logger av en test av den ferdige versjonen.
- Mock-test fra ren klone (fa59a65): alle README-steg virket. Testet via API-et: konto, opplasting av PDF, PPTX, DOCX, MD og bilde, quiz, repetisjon til alle feil var ryddet, treningskort, sammendrag, chat, historikk, arkivering og sletting av konto. pytest 1068/1068, Vitest 1084/1084.
- Ikke testet: live-modus med egen nøkkel, Google-innlogging og klikking i nettleseren.

### Åpne punkter
- Les gjennom de nye svarene i 5.2, 5.4, 5.5, 6.1 og 7.3, og skriv dem om med egne ord.
- Live-modus fra en ren klone med egen nøkkel gjenstår.
