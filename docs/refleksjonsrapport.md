# Refleksjonsrapport – Programmering med KI

> **UTKAST.** Skrevet av Claude Code på grunnlag av gruppens sesjonslogger (`.logs/`), beslutningslogger (`.memlog.md`), Git-historikken, specene med kodegjennomgangene og Bårds tilbakemeldinger. Gruppen må lese gjennom, rette og skrive om det som ikke stemmer med egen opplevelse, og skrive de personlige refleksjonene i 7.4 selv. Fjern denne boksen før innlevering.

## 1. Gruppeinformasjon

**Gruppenavn:** G25 kanestrom-voloshyn («Sherlock and Watson»)

**Gruppemedlemmer:**
- Cristoffer Mathias Kanestrøm – [Student-ID/e-post]
- Ihor Voloshyn – [Student-ID/e-post]

**Dato:** [DD.MM.ÅÅÅÅ]

**Repository:** https://github.com/IBE160-2026/G25-kanestrom-voloshyn

---

## 2. Utviklingsprosessen

### 2.1 Oversikt over prosjektet

Vi har laget **AI Study Buddy**, en webapp der studenter laster opp sitt eget studiemateriale (PDF, lysbilder, Word, tekst og bilder av håndskrevne notater) og får det gjort om til noe de kan øve på:
- quizer med umiddelbar tilbakemelding og kildehenvisning;
- treningskort (flashcards);
- sammendrag av en fil eller et emne;
- en chat som svarer på spørsmål ut fra materialet og alltid viser hvor svaret kommer fra.

Det som skiller appen fra konkurrenter som NotebookLM og Quizlet, er **Mistake Review**. Hvert feil svar i en quiz lagres som en «feil», og appen lager nye øvingsspørsmål rettet mot akkurat det studenten bommet på, til feilen er ryddet.

Hovedmålet var en sammenhengende arbeidsflyt: *last opp én gang, øv på mange måter, gå gjennom det du svarte feil på.* Alt knyttes til et prosjekt som studenten kan lukke og komme tilbake til.

Den ferdige V1 dekker 30 funksjonelle krav (FR-1 til FR-30) fordelt på 7 epics og 32 user stories. Ved siden av kjernefunksjonene har den:
- innlogging med e-post eller Google;
- opplasting av bilder fra mobilen via en QR-kode;
- arkivering og sletting av prosjekter;
- et fullt tospråklig grensesnitt (norsk og engelsk);
- en testmodus som lar sensor kjøre hele appen uten egen API-nøkkel.

Appen kjører lokalt i en Docker-container, i tråd med Bårds avklaring om at publisering ikke er et krav.

### 2.2 Arbeidsmetodikk

**Hvordan vi startet.** I begynnelsen var vi veldig usikre på hvordan BMAD-rammeverket fungerte og hvordan vi skulle jobbe med det. Vi hadde heller ikke vært så mye borti GitHub før, så det var ganske mye nytt. Derfor bestemte vi oss for å gjøre det sammen. Vi satt på en Discord-samtale, og prosjektet lå i en mappe på min (Cristoffers) PC, med Claude Code åpen i VS Code. Det var mest praktisk, fordi vi der kunne følge med på tokenforbruket og hadde enkel tilgang til Git gjennom utvidelsen i VS Code. Ihor brukte ofte ChatGPT til å formulere prompter på sin side, og ga dem til meg, og jeg limte dem inn i Claude. Ellers skrev vi direkte til Claude.

Før vi startet med selve prosjektet, satte vi oss ned og fant ut hva vi skulle lage. Vi tegnet layouten omtrent slik vi ville ha den i Paint, og argumenterte for og imot forskjellige løsninger, til vi hadde samme visjon for hvordan appen skulle være. Først da begynte vi å svare på spørsmålene Claude stilte for de forskjellige dokumentene i BMAD.

**Hvordan vi fordelte arbeidet.** Vi begynte med product brief og gikk videre til PRD-en sammen. Men det var vanskelig å finne tid der vi begge kunne samtidig, så vi fant ofte én dag i uka der vi satt sammen og fullførte én og én ting. Vi ble ikke helt ferdige med PRD-en på den måten, og fant ut at det gikk for tregt. Derfor delte vi arbeidsflyten mellom oss:

- **Planlegging:** Jeg fullførte PRD-en og tok UX og design, mens Ihor tok arkitekturen og brøt kravene ned i epics og stories.
- **Implementering:** Vi tok annenhver epic og sa tydelig fra om hvem som tok hva. Ihor tok Epic 1 (app-skjelett, språk, konto og innlogging) og senere Epic 4 og 5 (treningskort, sammendrag, chat og historikk). Jeg tok Epic 2 og 3 (prosjekter, opplasting, emner, quiz og repetisjon av feil) og Epic 6 og 7 (mobilopplasting, arkivering, sletting, innstillinger og tospråklighet). Fra 5. til 30. november ble det 192 commits fra Cristoffer og 83 fra Ihor.

Mens den ene jobbet med sin del, jobbet den andre på en egen Git-gren. Vi prøvde å ikke merge samtidig: den ene merget først, og den andre gjorde en `git pull` for å oppdatere sin gren med det som var lagt ut. Når noe var uklart, fant vi ut av det i boka Bård har gitt ut på Pytagoras Forlag, som var en fin steg-for-steg-guide. Claude var også flink til å forklare hva neste steg var, og stilte oss alltid spørsmål i stedet for å bare gjøre noe.

**Kommunikasjon.** Det meste gikk gjennom Discord, med en samtale omtrent én gang i uka på 2–4 timer. Vi var av og til i timene til Bård, men Ihor hadde ofte jobb, eller tidspunktet passet dårlig. Etter at vi delte arbeidet, så vi ikke så mye på hvor lang tid vi brukte, men sørget for at vi var ferdige med vår del til neste gang vi snakket sammen. Hadde én av oss en travel periode, sa vi fra, og den andre tok mer. Det jevnet seg ut, og vi synes arbeidsfordelingen ble balansert.

Vi hadde begge et Claude-abonnement. Først tenkte vi å bruke bare ett, men det ville ikke gitt nok tokens til å jobbe effektivt, så jeg tok også et abonnement. Da kunne vi fordele forbruket: når den ene hadde brukt opp sine tokens, sendte vi beskjed og et skjermbilde, og den andre fortsatte.

**Bruk av KI i prosessen.** Nesten alt arbeid gikk gjennom Claude Code med BMAD-rammeverket (v6), der hver rolle er en egen arbeidsflyt: product brief, PRD, UX, arkitektur, epics og stories, og implementering (`bmad-build`). Vår rolle var «kunden»: vi svarte på spørsmålene agentene stilte, godkjente eller avviste forslag, testet i nettleseren og tok beslutningene. Begge førte i tillegg en logg for hver arbeidsøkt i `.logs/`, som vi leste når vi skulle fortsette på hverandres arbeid.

### 2.3 Teknologi og verktøy

- **Frontend:** React med Vite, i JavaScript; CSS Modules med design-tokens; `react-i18next` for norsk og engelsk.
- **Backend:** Python med FastAPI (asynkron), styrt med `uv`. Bakgrunnsjobber kjører i samme prosess (ingen kø eller egne workers).
- **Database og lagring:** Supabase (Postgres, Auth og Storage), kjørt lokalt med Supabase CLI. Skjemaet endres bare gjennom SQL-migreringer.
- **Språkmodell i appen:** OpenRouter via `openai`-SDK-en, samlet i én «gateway». Den har en mock-modus (`LLM_MODE=mock`) med ferdige svar, slik at appen og testene kan kjøres uten nøkkel og uten kostnad.
- **Testing:** pytest mot lokal Supabase i backend (1067 tester) og Vitest med Testing Library i frontend (1084 tester). `oxlint` brukes som linter.
- **Drift:** Docker og Docker Compose, Mailpit for e-post lokalt, og ntfy for varsler til mobilen når agenten trengte oss.
- **KI-verktøy:** Claude Code (Claude Opus) med BMAD v6. Kodegjennomganger ble gjort av flere uavhengige reviewer-agenter.
- **Andre verktøy:** VS Code, GitHub CLI, Git Bash/PowerShell på Windows.

### 2.4 Utviklingsfaser

**Fase 1: Planlegging (september–5. november)**

*Hva vi gjorde:*
1. **Product brief:** Brainstorming og product brief.
2. **Etter Bårds tilbakemelding:** han ga «godt utgangspunkt med justeringer» og pekte på tre ting. Det trengtes en testmodus så sensor slipper vår nøkkel, testbare suksesskriterier og avklart filhåndtering. Han advarte også mot at seks funksjoner var for mye.
3. **PRD:** her ble svarene på dette:
   - en egen testmodus (FR-30);
   - kildehenvisning på alt KI-generert;
   - faste grenser for filtyper og størrelse;
   - innlogging.

   Etter Bårds tilbakemelding på PRD-en innførte vi en rangering i kjernekrav («Core») og utvidelser («Extension»), med en rekkefølge for hva som skulle kuttes først.
4. **UX:** to dokumenter, ett for utseende (DESIGN.md) og ett for oppførsel og tekster (EXPERIENCE.md), samt HTML-skisser.
5. **Arkitektur:** en «spine» med 29 arkitekturbeslutninger (AD-1 til AD-29), for eksempel:
   - alle KI-kall går gjennom én gateway;
   - bare én tjeneste skriver feil;
   - aldri et KI-kall inne i en åpen databasetransaksjon.
6. **Stories:** til slutt 7 epics og 32 stories, og en sprintplan.

*Hvordan vi brukte KI:* Hver fase var en samtale med en BMAD-agent. Agenten spurte, foreslo og skrev dokumentet, og vi rettet. Hver beslutning ble logget i en `.memlog.md` per dokument. Promptene og svarene ligger i sesjonsloggene. Et typisk mønster var at agenten foreslo et svar merket `[ASSUMPTION]`, og at vi enten godkjente det eller skrev det om. Et eksempel er spørsmålet om studentene trengte et personvernvarsel, siden materialet sendes til en ekstern KI-tjeneste. Det stod som et åpent spørsmål til vi bestemte at det skulle vises før første opplasting (FR-6). Vi brukte også KI til å sjekke dokumentene mot hverandre, med en egen konsistenssjekk mellom PRD, UX og arkitektur.

**Fase 2: Utvikling (5.–30. november)**

*Hva vi gjorde:* Stories ble bygget én og én, ofte to parallelt (én hver), med denne syklusen:
1. **Spec:** agenten undersøkte koden og skrev en kort spec med akseptkriterier og en tabell over kanttilfeller. Åpne spørsmål ble lagt fram for oss.
2. **Godkjenning:** vi godkjente specen (et «checkpoint»).
3. **Bygging:** en implementeringsagent bygget etter specen, med tester.
4. **Gjennomgang:** tre uavhengige reviewer-agenter gikk gjennom endringene. *Blind Hunter* leter etter feil uten å kjenne specen, *Edge Case Hunter* leter etter kanttilfeller, og *Verification Gap* ser etter oppførsel som ikke er testet.
5. **Retting:** hovedagenten sorterte funnene. Ekte feil ble rettet, feil i selve specen sendte arbeidet tilbake til planleggingen, og resten ble avvist med begrunnelse.
6. **Manuell sjekk og merge:** vi testet i nettleseren og merget.

Til sammen ble det skrevet 38 specs med gjennomgangslogg, og reviewerne leverte rundt 750 funn. Omtrent 355 ble rettet, rundt 300 avvist med begrunnelse og 24 utsatt til `deferred-work.md`. Åtte ganger viste funnene at noe i kravene var uklart, og da måtte vi bestemme.

*Hvordan vi brukte KI:*
- **Nattkjøring:** Story 7.3 og 7.4 ble bygget i en nattkjøring uten tilsyn. Agenten fikk lov til å gå videre på egen hånd, men merket alle beslutninger og nye tekster «venter på Cristoffers godkjenning» til neste morgen.
- **Spørsmål via mobilen:** når vi var borte, sendte agenten spørsmål via ntfy til mobilen, og vi svarte derfra.
- **Siste dag:** KI hjalp oss også å rydde. Sesjonsloggene hadde rundt 25 åpne punkter, og agenten sorterte dem i beslutninger, dokumentoppdateringer, arkitekturendringer og kode, med en anbefaling for hver.

---

## 3. Utfordringer og løsninger

### 3.1 Tekniske utfordringer

**Utfordring 1: Google-innlogging og kontoer som noen andre har registrert**
- *Problem:* Noen kan registrere en konto med en annen persons e-postadresse uten å bekrefte den. Når den virkelige eieren senere logger inn med Google, deler de to kontoen, og den første kjenner fortsatt passordet.
- *Løsning:* En «overtakelse» (AD-19). Hvis en ubekreftet konto får en Google-identitet, settes et tilfeldig passord, alle økter avsluttes, og studenten får et varsel. Underveis fant vi ut at Supabase ikke har et admin-kall for å fjerne en Google-kobling. Koden måtte derfor bruke studentens eget token, og arkitekturen ble endret.
- *KI sin rolle:* KI foreslo løsningen og fant selv flere hull i kodegjennomgangene, blant annet at en kobling for hånd med en *annen* e-post kunne utløse overtakelsen. Samtidig var det KI som foreslo denne detaljrike løsningen i utgangspunktet. Bård spurte i tilbakemeldingen på PRD-en om vi hadde vurdert hva den koster å bygge og teste. Svaret er ærlig talt: ikke godt nok på forhånd (se 4.2).

**Utfordring 2: Utviklingsmiljøet på Windows**
- *Problem:* Supabase lokalt stoppet flere ganger uten tydelig feil. Windows hadde reservert et portområde (54288–54387) som Supabase-databasen bruker (54322). I tillegg endret Supabase CLI 3.0 (2. november) `db push` slik at den traff den lokale databasen, og Vitest feilet fra Git Bash på grunn av en liten «c:» i stien.
- *Løsning:* Å starte Windows-tjenesten `winnat` på nytt som administrator, låse Supabase CLI til versjon 2.122.0 (skrevet inn i arkitekturen) og kjøre frontend-tester fra PowerShell.
- *KI sin rolle:* KI fant årsaken raskt ved å lese portreservasjonene og feilmeldingene, men kunne ikke rette det selv, fordi det krevde administratorrettigheter. At versjonen måtte låses og skrives inn i arkitekturen, ble en regel fordi en ny hovedversjon kom midt i prosjektet.

**Utfordring 3: Ustabile tester og «grønne» tester som ikke testet nok**
- *Problem:* Noen frontend-tester fikk tidsavbrudd når hele suiten kjørte parallelt, men ikke alene. Et annet og mer alvorlig problem var at reviewerne flere ganger viste at testene ikke fanget det de skulle. I Story 7.5 ville for eksempel testen for hardkodet tekst ikke oppdage tekst ved siden av en variabel (`<p>Hei {navn}</p>`).
- *Løsning:* Testene ble strammet inn og fikk egne «selvtester» som viser at de faktisk fanger feilen. Tidsavbruddene er kjent og står som åpent punkt.
- *KI sin rolle:* Både problem og løsning. KI skrev testene som var for snevre, og KI-reviewerne fant det.

**Utfordring 4: Sikkerhetshull som ingen hadde spurt etter**
- *Problem:* Helt til slutt gjorde vi en egen sikkerhetsgjennomgang. Vi brukte sjekklistene i biblioteket *Anthropic Cybersecurity Skills* (OWASP API Top 10, sikkerhetsheadere, prompt injection og hemmelighetsskanning) mot koden og den lokale appen. Den fant at appen manglet alle vanlige sikkerhetsheadere: ingen Content-Security-Policy, ingen beskyttelse mot at siden rammes inn av en annen side (clickjacking), ingen `nosniff` og ingen `Referrer-Policy`. Ingen av de 32 storyene eller de rundt 750 review-funnene hadde fanget dette.
- *Løsning:* Alle svar fra serveren får nå disse headerne. CSP-en tillater bare det appen faktisk bruker. Vi la til en test og sjekket i nettleseren at innlogging, registrering og prosjektsidene virker uten feil. Resten av gjennomgangen var ren: tilgang til andres data er blokkert og testet, ingen nøkler i Git-historikken, 0 sårbarheter i `npm audit`, og ingen steder der KI-svar kan kjøre som kode. Rapporten ligger i `docs/sikkerhetsgjennomgang.md`.
- *KI sin rolle:* KI bygget det vi ba om, og reviewerne sjekket det vi hadde beskrevet. Det ingen hadde beskrevet, ble heller ikke sjekket. Sikkerhet må være et eget krav, ikke noe man forventer at KI tar med av seg selv.

### 3.2 Samarbeidsutfordringer

- **Å være to:** Vi hadde gått i klasse sammen før, så vi visste at samarbeidet ville fungere. At vi var to i stedet for fire, gjorde det enklere å fordele oppgavene uten at det ble for lite å gjøre per person.
- **Språkkontroll:** Ihor er fra Ukraina og snakker godt norsk, men jeg gikk gjennom de norske tekstene i Epic 1 ekstra for å være sikker på at de var riktige fra starten.
- **Dobbeltarbeid og merge-kaos:** Én gang brukte Ihor lang tid på en liten del av en story. Jeg var ferdig med mitt, purret og bestemte til slutt å gjøre den ferdig selv, fordi det ville gå fort. Det viste seg at Ihor akkurat var ferdig og skulle merge samtidig. Vi hadde begge bygget passordtilbakestilling og Google-innlogging (Story 1.5 og 1.6), og det ble merge-konflikter vi måtte rydde opp i. Det var min feil, fordi jeg tok over noe som egentlig var Ihors uten å avtale det. Etterpå var vi tydeligere på hvem som tok hva.
- **Godkjenninger som hopet seg opp:** De endelige dokumentene (PRD, UX, arkitektur) var låst. Hver avvikende beslutning krevde godkjenning fra en av oss, og noen tekster krevde begge. Det ble mange åpne godkjenningspunkter. Vi løste det til slutt ved å samle dem, og ved at jeg, som har norsk som morsmål, alene godkjenner norsk tekst.
- **Å holde oss oppdatert:** Når begge jobbet raskt med agenter, kom det mange commits på kort tid. Regelen om å kjøre `git pull` først, og å lese den andres sesjonslogg, var det som gjorde det håndterbart.

### 3.3 KI-spesifikke utfordringer

- **Feil som så riktige ut:** KI skrev ofte kode som gikk gjennom testene, men hadde en logisk feil som bare reviewerne fant. Ett eksempel: et prosjekt slettet for godt midt i et chat-svar ville gitt meldingen «gjenopprett prosjektet», selv om det ikke lenger kunne gjenopprettes.
- **Små, rare feil i verktøybruken:** Agenten fikk et usynlig kontrolltegn (backspace) inn i et regulært uttrykk via et skript, og en annen gang byttet et skript om på linjer i en test. Begge ble oppdaget fordi agenten sjekket resultatet, men det viser at KI-ens egne redigeringsverktøy også kan feile.
- **Kontekst og hukommelse:** Lange økter førte til at samtalen ble oppsummert, og detaljer kunne forsvinne. Sesjonsloggene, beslutningsloggene og AGENTS.md (prosjektets regler for agenter) var vår «hukommelse» utenfor samtalen.
- **Sikkerhetssperrer:** Claude Codes automatiske sperre stoppet flere ganger handlinger vi ikke hadde godkjent uttrykkelig, for eksempel endringer i et låst dokument. Det var irriterende i øyeblikket, men riktig hver gang.
- **Kostnad og grenser:** Parallelle reviewere og nattkjøringer bruker mye tokens, og én kjøring ble avbrutt av en «rate limit» og fortsatte neste dag.

---

## 4. Kritisk vurdering av KI sin påvirkning

### 4.1 Fordeler med KI-assistanse

**Effektivitet og produktivitet:** Uten KI hadde vi ikke kommet i nærheten av dette omfanget på ett semester:
- 30 krav og 32 stories, som ble til omtrent 29 000 linjer applikasjonskode og 47 000 linjer tester;
- strømmende chat-svar, bakgrunnsjobber med avbryt og fremdrift, og sikker kontosletting.

Implementeringen tok under fire uker. Ting som vanligvis tar lang tid, gikk på minutter, for eksempel en databasemigrering med tilhørende tester, et komplett oversettelsesoppsett, eller å finne hvorfor en Supabase-port var blokkert.

**Struktur og oversikt:** Vi har begge brukt KI til programmering før, men aldri med et rammeverk som BMAD. Vår erfaring var at når et prosjekt blir større, blir det fort vanskelig for Claude å huske alt, og den begynner å gjøre tilfeldige feil, slik det også ville vært for én person som skal huske og gjøre alt. Med BMAD var det en stor lettelse: dokumentasjonen var oversiktlig, hvert dokument ble godkjent eller ikke godkjent før vi gikk videre, og vi følte at vi hadde kontroll hele tiden. Det tok tid å lære, men nå sitter det.

**Læring og forståelse:** Vi lærte mye om *hvordan programvare planlegges*, fordi BMAD tvang oss gjennom alle rollene: analytiker, produktsjef, UX-designer, arkitekt, utvikler og kvalitetssikrer. Vi forstår nå hvorfor en PRD skiller mellom *hva* og *hvordan*, hvorfor arkitekturbeslutninger trenger en «hva hindrer dette»-begrunnelse, og hvordan transaksjoner og bakgrunnsjobber henger sammen. Vi lærte også mye av å lese reviewernes funn.

**Kvalitet på koden:** Den største kvalitetsgevinsten kom fra de uavhengige reviewer-agentene. Rundt 355 rettede funn er feil som ellers kunne ha nådd sensor:
- en commit som skjedde *etter* at svaret var sendt, slik at en feilet lagring likevel ga «OK»;
- en utlogging som ikke slettet den lokale økten;
- en passordtilbakestilling som etterlot en full innlogging hvis studenten avbrøt halvveis.

### 4.2 Begrensninger og ulemper

**Kvalitet og pålitelighet:**
- **Første forslag var ofte feil:** KI skrev sjelden helt riktig kode første gang. Gjennomsnittlig ga hver story rundt 20 funn i gjennomgangen, og noen av dem var alvorlige.
- **Selvsikre påstander:** KI kunne si at noe var «testet» eller «matcher designet» uten at det stemte helt. Vi lærte å be om bevis: testutskrift, en konkret linje eller et skjermbilde.

**Omfanget vokste:**
- Bård anbefalte å begrense V1 til PDF og tekst, uten innlogging, med lokal lagring. Vi gjorde det motsatte. KI gjorde det så lett å legge til «bare én ting til» (Google-innlogging, mobilopplasting, temaer, aksentfarger, et slipp-overlegg) at omfanget nesten doblet seg.
- Mye av det er godt laget, men det tok tid fra kjerneflyten og ga mange flere tester og godkjenninger.
- Bårds spørsmål om hvilke KI-forslag vi godtok uten å spørre hva de kostet å bygge og teste, treffer godt. Overtakelsen av Google-kontoer (FR-19) er det tydeligste eksemplet.

**Avhengighet og forståelse:** Vi kan forklare arkitekturen og hovedflytene, men det er deler av koden vi aldri har lest linje for linje, for eksempel detaljene i strømming av chat-svar og jobbkjøreren. Hvis noe i dypet feiler, må vi trolig spørre KI igjen. Det er en reell avhengighet.

**Kreativitet og problemløsning:** På det tekniske tok KI ofte valget før vi rakk å tenke selv. Et forslag med tre alternativer og en anbefaling er lett å bare godta. På produktsiden var det motsatt: hva appen skulle gjøre, hva som var viktigst, og hvordan tekstene skulle låte, var våre valg.

### 4.3 Sammenligning: Med og uten KI

Uten KI hadde vi realistisk laget kjerneflyten Bård anbefalte, kanskje med quiz og feilgjennomgang, uten innlogging, uten tospråklighet og med langt færre tester. Vi hadde trolig *forstått* hver linje bedre, og vi hadde lært mer om selve programmeringen. Til gjengjeld ville resultatet vært mindre, mindre robust og dårligere testet. Planleggingsdokumentene (PRD, UX, arkitektur) hadde vi neppe skrevet i det hele tatt.

Med KI ble resultatet bedre som produkt. Læringen flyttet seg fra «hvordan skriver jeg dette» til «hvordan beskriver, kontrollerer og styrer jeg det».

### 4.4 Samlet vurdering

KI var en tydelig netto positiv faktor for sluttresultatet, men bare fordi vi hadde en struktur som fanget feilene:
- planlegging før koding;
- en spec og godkjenning før hver story;
- uavhengige reviewere;
- tester mot ekte database;
- logger og låste dokumenter.

Den viktigste lærdommen er at **KI må kvalitetssikres av noe annet enn seg selv i samme samtale**. Når samme agent skrev og godkjente, slapp feil gjennom. Når uavhengige agenter og vi selv sjekket, ble kvaliteten god.

---

## 5. Etiske implikasjoner

### 5.1 Ansvar og eierskap

Vi er ansvarlige for koden, selv om KI har skrevet det meste. Vi valgte å ta den i bruk, godkjente specene og merget den. Derfor la vi inn regler som gjør ansvaret praktisk:
- ingen merge før tester og gjennomgang;
- låste dokumenter som bare endres med uttrykkelig godkjenning fra en av oss;
- en sjekk av nøkler og hemmeligheter, som aldri ligger i repoet.

Når det gjelder opphavsrett, er det uklart hvem som eier KI-generert kode. I et studieprosjekt er det mindre viktig, men vi passet på å ikke legge lærebøker, lysbilder eller kursfiler i repoet, bare selvlaget testmateriale. Av samme grunn la vi ikke inn rapportmalen fra Canvas.

### 5.2 Transparens

Vi mener KI-bruk bør være helt åpen, og i dette prosjektet er den dokumentert i repoet:
- **Commits:** hver commit laget med KI har en «Co-Authored-By: Claude»-linje.
- **Sesjonslogger:** de viser oppgave, plan og resultat for hver økt.
- **Beslutningslogger:** de viser hvem som bestemte hva.
- **Specene:** de viser hvert review-funn og hva som skjedde med det.

Også denne rapporten ble skrevet som utkast av KI fra disse kildene, og så redigert av oss. Å ikke være åpen om KI-bruk ville gjort det umulig for sensor å vurdere hva vi faktisk har lært, og ville vært uærlig overfor medstudenter.

### 5.3 Påvirkning på læring og kompetanse

Risikoen er at man blir en god *bestiller* av kode uten å bli en god *leser* av kode. Ferdigheter vi risikerer å ikke utvikle godt nok:
- feilsøking fra bunnen av;
- å skrive algoritmer selv;
- å kjenne biblioteker i detalj.

Ferdigheter vi utviklet bedre enn vi ellers ville:
- kravspesifikasjon og arkitektur;
- å lese og vurdere kode og testdekning;
- å stille presise spørsmål.

Balansen vi mener er riktig, er å la KI skrive, men selv kunne forklare hver beslutning, og å lese nøkkeldelene av koden.

### 5.4 Arbeidsmarkedet

Rene «skriv kode etter spesifikasjon»-oppgaver blir trolig færre. Disse rollene blir viktigere:
- de som kan definere problemet (produkt og krav);
- de som kan sette rammene (arkitektur og sikkerhet);
- de som kan kvalitetssikre (testing og review).

Det BMAD kaller agentroller, er i praksis de samme rollene som et utviklingsteam har, og det er nettopp der vi tror mennesker fortsatt trengs. For oss betyr det at vi bør bli gode på det KI er dårlig på: å vurdere, prioritere og si nei.

### 5.5 Datasikkerhet

**Våre egne data til KI-verktøyet:**
- Vi delte hele kodebasen med KI-verktøyet, men ingen hemmeligheter. Nøkler ligger bare i `.env`, som er utenfor Git.
- Agenten hadde regler mot å sende personopplysninger til eksterne tjenester.
- Vi ga den aldri passord eller betalingsinformasjon.

**Brukernes data i appen:**
- Studentens materiale sendes til en ekstern KI-tjeneste (OpenRouter). Derfor viser appen et personvernvarsel før første opplasting og bruker bare leverandører som ikke lagrer dataene (AD-3).
- Studenten kan slette prosjekter og hele kontoen sin, inkludert filer (FR-24, FR-28).

**Sikkerhetshull som ble funnet og rettet underveis:**

| Hull | Hvordan det ble funnet | Rettet med |
| --- | --- | --- |
| Ingen sikkerhetsheadere eller CSP | Egen sikkerhetsgjennomgang 30.11 | Headere og CSP på alle svar, med test |
| En Google-konto koblet for hånd med *annen* e-post kunne utløse overtakelse og «bekrefte» e-posten | Uavhengig arkitektur-reviewer | Vakten kjører i innloggingssjekken før overtakelsen |
| «Send bekreftelseslenken på nytt» kunne brukes til å sende mange e-poster til en annen persons innboks | Egen gjennomgang av åpne punkter | Maks én per minutt og fem per døgn |
| Ubegrenset antall e-poster for passordtilbakestilling til hvilken som helst adresse | Kodegjennomgang (Story 1.5) | Ventetid på 60 sekunder per adresse |
| Å avbryte en passordtilbakestilling halvveis etterlot en full innlogging | Kodegjennomgang (Story 1.5) | Rettet i samme story, med en test for tilfellet |
| Utlogging kunne la den lokale økten ligge igjen | Kodegjennomgang (Story 1.4) | Rettet i samme story |
| Filer ble liggende i lagringen hvis slettingen feilet etter «Slett for godt» eller kontosletting | Kodegjennomgang (Story 7.2 og 7.4) | Timevis opprydding av mapper uten prosjekt |

To ting står igjen: Python-avhengighetene er ikke skannet for kjente sårbarheter. Og den som sletter kontoen og registrerer seg på nytt med samme e-post, får nye daglige grenser. Det siste er lagt inn som et V2-punkt.

Vi lærte at sikkerhet med KI handler like mye om hva man *gir* modellen, som om koden den skriver. Og at KI bare sikrer det man ber den om.

---

## 6. Teknologiske implikasjoner

### 6.1 Kodekvalitet og vedlikehold

KI-koden er stort sett ryddig, konsekvent og godt kommentert, ofte mer enn vi ville skrevet selv. Utfordringen er *mengden*. Det kom mye kode raskt, og det er mer å vedlikeholde enn et lite team ellers ville laget. Kommentarer og dokumentasjon kan også bli utdaterte. Reviewerne fant flere steder der en kommentar eller et dokument sa noe annet enn koden. Feilsøking er lettere når hver endring har en spec og en logg som forklarer *hvorfor*.

### 6.2 Standarder og beste praksis

KI fulgte stort sett god praksis, men ikke alltid:
- En ny hovedversjon av Supabase CLI kom midt i prosjektet med en endring som kunne gått ut over databasen. Versjonen måtte låses som en regel i arkitekturen, ellers ville den blitt oppgradert.
- En databasecommit skjedde etter at svaret til brukeren var sendt.
- Testene var for snevre, som beskrevet i 3.1.

Arkitekturdokumentet ble vårt viktigste verktøy her. Når en regel stod skrevet, for eksempel «aldri et KI-kall i en åpen skrivetransaksjon», fulgte KI den. Når den ikke stod skrevet, valgte KI forskjellig fra gang til gang. Å validere forslagene mot skrevne regler og tester var avgjørende.

### 6.3 Fremtidig utvikling

Vi tror programvareutvikling går mot at mennesker skriver krav, regler og tester, og at agenter skriver mesteparten av koden og gjennomgår hverandre. Ferdighetene som blir viktigere, er:
- presis skriving;
- systemforståelse;
- kvalitetssikring;
- dømmekraft om omfang.

Våre anbefalinger:
- planlegg før du koder;
- skriv beslutningene ned;
- la uavhengige agenter se over arbeidet;
- test mot ekte systemer;
- les nøkkeldelene selv.

---

## 7. Konklusjon og læring

### 7.1 Viktigste lærdommer

1. **Planlegging lønner seg mer med KI, ikke mindre.** PRD, UX og arkitektur gjorde at agentene bygget det samme produktet uke etter uke, selv når vi jobbet parallelt.
2. **KI må sjekkes av noe annet enn seg selv.** Uavhengige reviewere og tester mot ekte database fant hundrevis av feil som så riktige ut.
3. **Sikkerhet må bestilles.** Ingen av storyene eller reviewene fanget de manglende sikkerhetsheaderne. Det gjorde først en egen sikkerhetsgjennomgang helt på slutten. Den burde vært et eget steg fra starten.
4. **Skriv ned det du bestemmer.** Logger og beslutningslogger var hukommelsen som overlevde lange samtaler og gjorde samarbeidet mulig.
5. **Omfang er den største risikoen.** Det er lett å legge til funksjoner med KI, men hver funksjon koster tester, godkjenninger og vedlikehold.
6. **Testmodus fra dag én.** Bårds råd om en mock-modus for KI-kallene gjorde at både sensor og testene våre kan kjøre alt gratis og forutsigbart.

### 7.2 Hva ville dere gjort annerledes?

- **Tekniske valg:** Vi ville fulgt Bårds råd og begrenset V1 mer: kjerneflyten først, utvidelsene etterpå. Vi ville også sjekket utviklingsmiljøet tidligere (porter og versjoner) og satt opp en kjøring fra en ren klone tidlig.
- **Bruk av KI:** Vi ville bedt KI vurdere kostnaden ved hvert forslag før vi godtok det, og satt grenser for hvor detaljert en løsning får være i V1. Vi ville også lest nøkkeldelene av koden underveis, ikke bare reviewernes oppsummeringer.
- **Samarbeid og organisering:** Vi ville fordelt alle epics tydelig fra starten for å unngå dobbeltarbeid, og hatt en fast rutine for godkjenninger i stedet for å la dem hope seg opp.

### 7.3 Anbefalinger

- **Råd om effektiv bruk av KI:**
  - Bruk et rammeverk som BMAD, som tvinger fram planlegging.
  - La agenten spørre deg i stedet for å gjette.
  - Godkjenn en spec før koding.
  - Be om bevis (tester, linjer) i stedet for å stole på «ferdig».
- **Fallgruver å unngå:**
  - omfang som vokser fordi det er lett;
  - tester som er grønne fordi de tester for lite;
  - å miste oversikten når to jobber parallelt med agenter;
  - hemmeligheter i repoet.
- **Beste praksis vi oppdaget:**
  - sesjonslogg etter hver økt;
  - låste dokumenter med eksplisitt godkjenning;
  - uavhengige reviewer-agenter;
  - mock-modus for alle KI-kall;
  - `feature/`-grener som merges først etter test og gjennomgang.

### 7.4 Personlig refleksjon (individuelt)

**Cristoffer Mathias Kanestrøm:**
Jeg har tidligere vært i tilfeldige grupper med folk som ikke engang er i Molde, der det tok lang tid å komme i gang, og der kontakten noen ganger forsvant helt fordi det ble for mye styr å få det på plass. Derfor betydde det mye at jeg kjente Ihor fra før og visste at han var en grei og oppegående person å samarbeide med.

[Resten skrives av Cristoffer: egen læring og utvikling, hva som var mest overraskende, og hva du tar med deg videre.]

**Ihor Voloshyn:**
[Skrives av Ihor selv: egen læring og utvikling, hva som var mest overraskende, og hva du tar med deg videre.]

---

## 8. Vedlegg

- GitHub-repository: https://github.com/IBE160-2026/G25-kanestrom-voloshyn
- Planleggingsdokumenter: `_bmad-output/planning-artifacts/` (brief, PRD, UX og arkitektur)
- Specs med kodegjennomganger: `_bmad-output/implementation-artifacts/`
- Sesjonslogger med prompter og resultater: `.logs/crikan01/` og `.logs/ihvol100/`
- Sikkerhetsgjennomgang: `docs/sikkerhetsgjennomgang.md`
- Kjøring av appen: `README.md`
- [Skjermbilder av applikasjonen]

---

**Ordantall:** [fylles inn når teksten er ferdig]
