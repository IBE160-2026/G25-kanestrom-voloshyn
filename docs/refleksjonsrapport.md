# Refleksjonsrapport – Programmering med KI

## 1. Gruppeinformasjon

**Gruppenavn:** G25 kanestrom-voloshyn («Sherlock and Watson»)

**Gruppemedlemmer:**

- Cristoffer Mathias Kanestrøm – 250947
- Ihor Voloshyn – 250344

**Dato:** 14.12.2026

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

**Hvordan vi fordelte arbeidet.** Vi begynte med product brief og gikk videre til PRD-en sammen. Men det var vanskelig å finne tid der vi begge kunne jobbe samtidig, så vi fant ofte én dag i uka der vi satt på Discord og fullførte én og én oppgave. Vi ble ikke helt ferdige med PRD-en på den måten, og fant ut at det gikk for tregt. Derfor delte vi arbeidsflyten mellom oss:

- **Planlegging:** Jeg fullførte PRD-en og tok UX og design, mens Ihor tok arkitekturen og brøt kravene ned i epics og stories.
- **Implementering:** Vi fordelte epicene mellom oss og sa tydelig fra om hvem som tok hva. Ihor tok Epic 1 (app-skjelett, språk, konto og innlogging) og senere Epic 4 og 5 (treningskort, sammendrag, chat og historikk). Jeg gikk gjennom språket i Epic 1, og tok så Epic 2 og 3 (prosjekter, opplasting, emner, quiz og repetisjon av feil) og Epic 6 og 7 (mobilopplasting, arkivering, sletting, innstillinger og tospråklighet). Fra 5. til 30. november ble det 192 commits fra meg og 83 fra Ihor. At jeg har flere commits, betyr ikke at jeg gjorde mye mer arbeid enn Ihor. Jeg hadde heller en vane med å lage flere og mindre commits.

Mens den ene jobbet med sin del, jobbet den andre på en egen Git-gren. Vi prøvde å ikke merge samtidig: den ene merget først, og den andre gjorde en `git pull` for å oppdatere sin gren med det som var lagt ut på `main`. Når noe var uklart, fant vi ut av det i boka Bård har gitt ut på Pytagoras Forlag, som var en fin steg-for-steg-guide. Claude var også flink til å forklare hva neste steg var, og stilte oss alltid spørsmål der vi ikke hadde vært tydelige nok eller ikke hadde svart.

**Kommunikasjon.** Det meste gikk gjennom Discord, med en samtale omtrent én gang i uka på 2–4 timer. Vi var av og til i timene til Bård, men Ihor hadde ofte jobb, eller tidspunktet passet dårlig. Etter at vi delte arbeidet, så fokuserte vi ikke på hvor lang tid vi brukte, men sørget for at vi var ferdige med vår del til neste gang vi snakket sammen. Hadde én av oss en travel periode, sa vi i fra, og den andre tok mer og vice versa. Det jevnet seg ut, og vi synes arbeidsfordelingen ble balansert.

Vi hadde begge et Claude-abonnement. Først tenkte vi å bruke bare ett, men det ville ikke ha gitt oss nok tokens til å jobbe effektivt, så jeg tok også et abonnement. Da kunne vi fordele forbruket: når den ene hadde brukt opp sine tokens, sendte vi beskjed og et skjermbilde, og den andre kunne fortsette på den samme epicen eller storyen.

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

**Fase 1: Planlegging (september–5. november).** Vi gikk gjennom product brief, PRD, UX (DESIGN.md og EXPERIENCE.md med HTML-skisser), arkitektur (29 beslutninger, AD-1 til AD-29) og til slutt 7 epics og 32 stories. Bårds tilbakemelding på briefen ga oss tre ting å løse: en testmodus så sensor slipper vår nøkkel (FR-30), testbare suksesskriterier og avklart filhåndtering. Han advarte også mot for mange funksjoner, og etter tilbakemeldingen på PRD-en delte vi kravene i kjernekrav («Core») og utvidelser («Extension») med en fast rekkefølge for hva som skulle kuttes først. Hver fase var en samtale med en BMAD-agent: den spurte, foreslo og skrev, og vi rettet. Usikre forslag ble merket `[ASSUMPTION]` til vi godkjente eller skrev dem om, og hver beslutning ble logget i en `.memlog.md`. Alle promptene og svarene fra hver økt ligger i sesjonsloggene i `.logs/` (se vedlegg).

**Fase 2: Utvikling (5.–30. november).** Hver story fulgte samme syklus: agenten skrev en kort spec med akseptkriterier, vi godkjente den, en implementeringsagent bygget med tester, og tre uavhengige reviewer-agenter gikk gjennom endringene (feil, kanttilfeller og utestet oppførsel). Ekte feil ble rettet, resten avvist med begrunnelse, og til slutt testet vi i nettleseren og merget. Til sammen ble det 38 specs og rundt 750 funn, der omtrent 355 ble rettet. Story 7.3 og 7.4 ble bygget i en nattkjøring der agenten merket alle beslutninger «venter på Cristoffers godkjenning», og når vi var borte, sendte agenten spørsmål til mobilen via ntfy eller via `/remote-control`-kommandoen i Claude Code.

---

## 3. Utfordringer og løsninger

### 3.1 Tekniske utfordringer

**Utfordring 1: Repetisjon av feil når en fil blir fjernet**

- *Problem:* Hvis du svarer feil i en quiz, havner spørsmålet automatisk i repetisjon av feil. Men studenten har full mulighet til å slette hva som helst i prosjektet sitt og fylle på med nye dokumenter. Hva skal skje med feilene når filen spørsmålet kom fra, blir fjernet? Skal de fjernes, eller fortsette å ligge der? Det hadde vi ikke tenkt på da vi planla.
- *Løsning:* Vi måtte finne løsninger underveis. Feilene blir liggende som standard og øves med det lagrede spørsmålet og forklaringen, men studenten kan velge å ta dem ut av repetisjonen når filen fjernes (FR-20). Historikken beholdes uansett. For å få det til måtte vi oppdatere PRD-en og designet. Det ble litt frem og tilbake, men vi fikk det til.
- *KI sin rolle:* Claude bygget løsningen når vi hadde bestemt oss, men det var vi som måtte se problemet og velge hva appen skulle gjøre.

**Utfordring 2: E-postkonto og Google-konto for samme person**

- *Problem:* Hvis noen først lager en vanlig konto med e-post og passord, og senere vil logge inn med Google-kontoen sin: skal Google-innloggingen ta over den gamle kontoen, eller skal det bli to separate kontoer? Og hvis noen har registrert en annen persons e-postadresse uten å bekrefte den?
- *Løsning:* En konto per e-postadresse. Er e-posten bekreftet, kobles Google til den samme kontoen. Er den ikke bekreftet, tar Google-innloggingen over kontoen: det gamle passordet slutter å virke og alle økter avsluttes (FR-19, AD-19).
- *KI sin rolle:* Det tok litt tid før Claude forsto løsningen vi ville fram til. Reviewerne fant senere flere hull, blant annet at en Google-kobling med en *annen* e-post kunne utløse overtakelsen. Bård spurte i tilbakemeldingen på PRD-en om vi hadde vurdert hva denne detaljerte løsningen kostet å bygge og teste. Ærlig talt: ikke godt nok på forhånd (se 4.2).

**Utfordring 3: Sikkerhetshull (Ekstra)**

- *Problem:* Helt til slutt gjorde vi en egen sikkerhetsgjennomgang med sjekklistene i biblioteket *Anthropic Cybersecurity Skills* (OWASP API Top 10, sikkerhetsheadere, prompt injection og hemmelighetsskanning). Den fant at appen manglet alle vanlige sikkerhetsheadere, blant annet Content-Security-Policy og beskyttelse mot clickjacking. Ingen av de 32 storyene eller de rundt 750 review-funnene hadde fanget dette.
- *Løsning:* Alle svar fra serveren får nå disse headerne, med en test, og vi sjekket i nettleseren at appen virker som før. Resten av gjennomgangen var ren. Rapporten ligger i `docs/sikkerhetsgjennomgang.md`.
- *KI sin rolle:* KI bygget det vi ba om, og reviewerne sjekket det vi hadde beskrevet. Det ingen hadde beskrevet, ble heller ikke sjekket.

### 3.2 Samarbeidsutfordringer

- **Å være to:** Vi hadde gått i klasse sammen før, så vi visste at samarbeidet ville fungere. At vi var to i stedet for fire, gjorde det enklere å fordele oppgavene uten at det ble for lite å gjøre per person. Informasjonsflyten, og det å få alle til å møte opp samtidig, ble også enklere jo færre vi var.
- **Språkkontroll:** Ihor er fra Ukraina og snakker veldig godt norsk, men jeg gikk gjennom de norske tekstene i Epic 1 ekstra for å justere dem og sørge for at det ikke ble følgefeil senere.
- **Dobbeltarbeid og merge-kaos:** Én gang brukte Ihor lang tid på en liten del av en story. Jeg var ferdig med mitt, purret og bestemte til slutt å gjøre den ferdig selv, fordi det ville gå fort. Det viste seg at Ihor akkurat var ferdig og skulle merge samtidig. Vi hadde begge bygget passordtilbakestilling og Google-innlogging (Story 1.5 og 1.6), og det ble merge-konflikter vi måtte rydde opp i. Det var min feil, fordi jeg tok over noe som egentlig var Ihors uten å avtale det. Etterpå var vi tydeligere på hvem som tok hva.
- **Godkjenninger som hopet seg opp:** De endelige dokumentene (PRD, UX, arkitektur) var låst. Hver avvikende beslutning krevde godkjenning fra en av oss, og noen tekster krevde begge. Det ble mange åpne godkjenningspunkter. Vi løste det til slutt ved å samle dem, og ved at jeg, som har norsk som morsmål, alene godkjenner norsk tekst.
- **Å holde oss oppdatert:** Når begge jobbet raskt med agenter, kom det mange commits på kort tid. Regelen om å kjøre `git pull` først, og å lese den andres sesjonslogg, var det som gjorde det håndterbart.

### 3.3 KI-spesifikke utfordringer

- **Lite som irriterte, mye som måtte sjekkes:** Med rammeverket gikk det ganske smooth, og vi husker ikke at Claude gjorde noe som irriterte oss direkte. Så lenge vi forklarte godt og spesifikt hva vi ville ha, fikk den det til akkurat, eller nesten akkurat, slik vi ville. Likevel fant reviewer-agentene mange feil som så riktige ut og gikk gjennom testene. For eksempel ville et prosjekt som ble slettet for godt midt i et chat-svar, gitt meldingen «gjenopprett prosjektet», selv om det ikke lenger kunne gjenopprettes.
- **Kontekst og hukommelse:** Lange økter førte til at samtalen ble oppsummert, og detaljer kunne forsvinne. Loggene og AGENTS.md (prosjektets regler for agentene) var hukommelsen vår utenfor samtalen.
- **Miljøet rundt:** Windows reserverte portene Supabase trenger, og en ny hovedversjon av Supabase CLI kom midt i prosjektet. Claude fant årsakene raskt, men vi måtte rette dem selv med administratorrettigheter og låse versjonen.
- **Tokengrensen:** Tokengrensen i Claude Code var et reelt problem. Derfor lot vi oftere Claude kjøre om natten, siden tokenforbruket var nullstilt igjen om morgenen, og vi kunne jobbe mye mer effektivt.

---

## 4. Kritisk vurdering av KI sin påvirkning

### 4.1 Fordeler med KI-assistanse

**Effektivitet og produktivitet:** Jeg (Cristoffer) har holdt på med webutvikling en god stund, så JavaScript, HTML og CSS hadde vi fått til uten KI. Men strukturen og oversikten vi har nå, hadde jeg ikke fått til like bra på noen måte. Claude følger beste praksis som jeg ikke har så godt inne ennå. Omfanget ble 30 krav og 32 stories, med omtrent 29 000 linjer applikasjonskode og 47 000 linjer tester, og implementeringen tok under fire uker.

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

**Omfanget vokste:** Bård anbefalte å begrense V1 til PDF og tekst, uten innlogging. Vi gjorde det motsatte og la til Google-innlogging, opplasting fra mobil, tospråklighet, temaer og mer. Det ga flere tester og godkjenninger, og Bårds spørsmål om hvilke KI-forslag vi godtok uten å spørre hva de kostet å bygge og teste, treffer godt. Overtakelsen av Google-kontoer (FR-19) er det tydeligste eksemplet. Likevel mener vi det var verdt det (se 4.3).

**Avhengighet og forståelse:** Jeg forstår ganske mye av koden og hvordan den settes i drift, fordi jeg drifter egne servere og nettsider og jobber mye med nettverk, og har jobbet med Docker tidligere. Jeg kunne rettet en del av appen uten Claude, men det hadde vært ineffektivt og tidkrevende å lete etter og feilsøke feil på egen hånd. Det er også deler av koden vi aldri har lest linje for linje, som strømmingen av chat-svar og jobbkjøreren.

**Kreativitet og problemløsning:** På det tekniske tok KI ofte valget før vi rakk å tenke selv. Et forslag med tre alternativer og en anbefaling er lett å bare godta. På produktsiden var det motsatt: hva appen skulle gjøre, hva som var viktigst, og hvordan tekstene skulle låte, var våre valg.

### 4.3 Sammenligning: Med og uten KI

Uten KI kunne vi laget appen, fordi vi har erfaring med programmering og webutvikling, men det hadde tatt mye mer tid. Det hadde vært et mye mer komplisert prosjekt å få alt til å henge sammen: koden, dokumentasjonen og ikke minst samarbeidet.

Vi kunne klart oss med bare PDF og unngått mange ting, men vi har lært mye av hvordan ting henger sammen og må gjøres på forskjellige måter. At vi faktisk klarte å lage disse tingene, er god som gull, fordi det betyr at vi kan designe og bygge noe slikt med KI på en effektiv og organisert måte. Et eksempel er tospråkligheten. Den kunne vi droppet, men den hjelper folk som ikke kan norsk, blant annet ukrainere som bor i Norge og fortsatt sliter med språket. Resultatet føles som et produkt man kunne solgt videre. Jeg hadde selv brukt det på skolen, og noen som har sett appen, har spurt om å få prøve en tidlig versjon.

Lærte vi mer eller mindre programmering? Vi hadde lært mer programmering uten KI, men mye av HTML og CSS er repetitivt arbeid, og der gjør KI jobben effektivt og sømløst. Det viktigste KI hjalp med, var å holde programmet i tråd med dokumentasjonen og planen hele tiden. Når et menneske står bak, er det fort å gå off-track eller glemme noe.

### 4.4 Samlet vurdering

KI var klart positivt for sluttresultatet, men bare fordi vi hadde en struktur som fanget feilene: planlegging før koding, godkjent spec før hver story, uavhengige reviewere, tester mot ekte database og logger. Når samme agent både skrev og godkjente, slapp KI-en av og til feil gjennom.

---

## 5. Etiske implikasjoner

### 5.1 Ansvar og eierskap

Den som er ansvarlig, er den som bruker verktøyet, altså oss. Anthropic har et visst ansvar for at Claude holder god kvalitet og fungerer, men det er absolutt vår jobb å sørge for at koden er riktig, og at det ikke finnes bakdører eller andre svakheter. Derfor merget vi ingenting før det var testet og gjennomgått, og de låste dokumentene kunne bare endres med godkjenning fra en av oss.

Når det gjelder copyright, mener vi at koden er vår. Det var vi som bestemte hva appen skulle gjøre, tok valgene underveis og godkjente hver endring. Claude var verktøyet, litt som en kalkulator eller en kompilator, og så vidt vi vet sier vilkårene til Anthropic at det brukeren får generert, tilhører brukeren. Samtidig er det et åpent spørsmål. KI-en har lært av enorme mengder kode som andre har skrevet, og vi kan ikke vite sikkert om en bit kode ligner for mye på noe som er lisensiert. I et kommersielt produkt ville vi derfor sjekket lisensene på avhengighetene og vært ekstra nøye med kode som ser «for ferdig» ut. For studiematerialet var regelen enkel: vi la aldri lærebøker, lysbilder eller annet kursmateriell i repoet, siden det er beskyttet av copyright, bare selvlaget testmateriale.

### 5.2 Transparens

Man bør være åpen om KI-bruk. Enten man bruker KI eller ikke, bør man være ærlig om det. Jeg vil si at det har noe å si for kunden om man har brukt Claude. Å kvalitetssikre og sørge for at alt fungerer som det skal, er uansett en viktig praksis. I prosjektet er KI-bruken dokumentert i repoet: commits laget med KI er merket «Co-Authored-By: Claude», og loggene og specene viser hva som ble gjort og bestemt.

### 5.3 Påvirkning på læring og kompetanse

Risikoen er at man ikke får programmering like godt i fingrene. Samtidig må også erfarne programmerere søke på nettet etter hvordan ting skrives, og ingen husker alle metodene. Der kan KI hjelpe veldig. Så lenge studenter bruker KI til å lære, og ikke bare til å få svaret, er det bra. Ser studenten bare etter svaret og ikke på alt rundt, lærer man ingenting.

### 5.4 Arbeidsmarkedet

KI er et veldig godt verktøy som kan effektivisere mye. Men noen bruker KI i jobbintervjuer og søker på jobber de egentlig ikke kan noe om, slik at svarene blir sømløse og perfekte. Det gjør at det nesten ikke går an å ha digitale intervjuer lenger. Når de så får jobben og ikke kan det de holder på med, er det en risiko, fordi KI bare kan gjøre så mye. Alle kan lage en nettside med KI, men kan du sørge for at sikkerheten er som den skal, eller at en bankterminal ikke blir hacket? En erfaren person som vet hva hen bruker KI til, og en uten erfaring vil få to helt forskjellige resultater med det samme verktøyet.

### 5.5 Datasikkerhet

Vi var forsiktige med å gi KI nøkler. API-nøkler og passord skal aldri ligge i GitHub-repoet, bare hos oss eller på serveren appen kjører på. Nøklene ligger i `.env`-filer som ikke er i Git, og vi ba KI om å ikke lese disse filene. Når en nøkkel måtte legges inn, kunne KI skrive den inn i fila med skall-kommandoer uten å lese innholdet. Skulle vi flyttet nøkler til en server, ville vi brukt en sikker forbindelse som SSH/SCP.

For brukernes data sender appen materialet til en ekstern KI-tjeneste, så den viser et personvernvarsel før første opplasting og bruker bare leverandører som ikke lagrer dataene. Studenten kan slette prosjekter og hele kontoen sin, med filer. Sikkerhetshullene vi fant og rettet underveis:

| Hull                                                                          | Hvordan det ble funnet             | Rettet med                            |
|-------------------------------------------------------------------------------|------------------------------------|---------------------------------------|
| Ingen sikkerhetsheadere eller CSP                                             | Egen sikkerhetsgjennomgang 30.11   | Headere og CSP på alle svar, med test |
| En Google-konto koblet for hånd med *annen* e-post kunne utløse overtakelse   | Uavhengig arkitektur-reviewer      | Sjekken kjører før overtakelsen       |
| «Send bekreftelseslenken på nytt» kunne brukes til å spamme en annens innboks | Gjennomgang av åpne punkter        | Maks én per minutt og fem per døgn    |
| Ubegrensede e-poster for tilbakestilling til hvilken som helst adresse        | Kodegjennomgang (Story 1.5)        | 60 sekunder mellom hver per adresse   |
| Avbrutt tilbakestilling etterlot en full innlogging                           | Kodegjennomgang (Story 1.5)        | Rettet i samme story, med test        |
| Utlogging kunne la den lokale økten ligge igjen                               | Kodegjennomgang (Story 1.4)        | Rettet i samme story                  |
| Filer ble liggende etter mislykket sletting                                   | Kodegjennomgang (Story 7.2 og 7.4) | Timevis opprydding                    |

Igjen står at Python-avhengighetene ikke er skannet, og at den som sletter kontoen og registrerer seg på nytt, får nye daglige grenser (lagt inn som V2-punkt).

---

## 6. Teknologiske implikasjoner

### 6.1 Kodekvalitet og vedlikehold

Vi tror kode skrevet av KI sammen med et menneske er enklere å vedlikeholde enn kode skrevet av ett menneske alene. Overtar du kode fra én person, kan det være veldig vanskelig å forstå hvordan den er tenkt, og du må nesten lære den på nytt. KI skriver koden med tanke på at flere skal lese og forstå den, og den bygger på det mange andre har brukt i sin kode, så den kjenner beste praksis. Med BMAD er i tillegg alt som skal være på plass, skrevet ned med begrunnelse. Det er fort gjort for én person å glemme hvordan noe var, men her står det i dokumentasjonen.

Ulempen er mengden: det kom mye kode raskt, og reviewerne fant flere steder der en kommentar eller et dokument sa noe annet enn koden. Derfor er det viktig at hver endring har en spec og en logg som forklarer *hvorfor*.

### 6.2 Standarder og beste praksis

Claude fulgte god praksis, og vi så lite som var utdatert. Det som hjalp mest, var at reglene stod skrevet i arkitekturdokumentet, for eksempel «aldri et KI-kall i en åpen databasetransaksjon». Når en regel stod skrevet, fulgte KI den. Når den ikke gjorde det, kunne KI velge forskjellig fra gang til gang, og da var testene og reviewerne det som fanget det.

### 6.3 Fremtidig utvikling

Vi tror rammeverk som BMAD blir nøkkelen i programvareutvikling de neste fem årene. Det viktigste blir å kunne lese og forstå kode, ikke nødvendigvis å skrive den selv, men slik at du kan forklare KI-en hva som bør endres og hvordan. Om fem år er det ikke programmeringsspråket som betyr mest, men hvilket språk du snakker. KI-en er mest trent på engelsk, så prompter du på norsk, må den bruke flere tokens på å tolke og oversette. Derfor tror vi det viktigste «programmeringsspråket» faktisk er engelsk: jo mer presist du klarer å uttrykke deg, jo tydeligere blir det for KI-en, og jo mer nøyaktig blir resultatet.

---

## 7. Konklusjon og læring

### 7.1 Viktigste lærdommer

1. **Kunnskap om KI går fort ut på dato.** Mye av det jeg trodde jeg visste om KI fra før, var nytt eller allerede utdatert. Informasjon som er tre måneder gammel kan være foreldet, så det gjelder å følge med på hva som er nytt og hvordan KI brukes på sitt fulle potensial.
2. **Bruk KI der den tar smarte valg.** I stedet for å bruke KI til dumme valg der den gjør mange feil, bør du legge opp arbeidet slik at den kan ta de smarteste valgene og gjøre minst mulig feil. Rammeverk som BMAD hjelper med akkurat det.
3. **Mer kontekst er ikke alltid bedre.** Før var det om å gjøre å gi KI-en mest mulig kontekst. Nå har det vist seg at jo mer kontekst de nyere modellene får, jo vanskeligere blir det for dem å huske alt, og jo dårligere presterer de.
4. **Git og GitHub.** Jeg kjente til Git, men hadde aldri brukt Git/GitHub i et prosjekt før. Det var veldig oversiktlig å hele tiden se hva som skjedde, hvem som hadde publisert, hvem som var medforfatter og hvem som hadde gjort hva. Med egne grener kunne vi jobbe på samme prosjekt uten å forstyrre eller ødelegge for hverandre.
5. **Verktøyene rundt KI-en.** Jeg lærte å bruke utvidelsene i Visual Studio Code og Claude i terminalen, og mange småtriks som kanskje er selvfølgelige for noen, men ikke for andre. Et eksempel er å sette opp statuslinjen i Claude, slik at terminalen viser tokenforbruk og hvor full konteksten er. Da slipper du at arbeidet plutselig stopper fordi du har gått tom for tokens. Det lønner seg også å spare på tokens: går et stort prosjekt tom, prøver KI-en å korte ned og ta snarveier.

### 7.2 Hva ville dere gjort annerledes?

- **Samarbeid:** Hvis jeg skulle hatt et prosjekt utenom skolen, ville jeg kanskje valgt folk jeg kjenner enda bedre og vet at jeg jobber godt sammen med. Men jeg kjenner Ihor ganske godt, så samarbeidet fungerte veldig bra.
- **Bruk av KI:** Nå som vi har gjort dette én gang, kan vi være enda mer effektive og raske i de ulike planleggingsfasene. Utenfor skolen ville jeg brukt KI på samme måte og med samme rammeverk når jeg lager nye apper, fordi det fungerte så bra.
- **Tekniske valg:** Vi synes de fleste tekniske valgene var gode. Den største svakheten er at KI-en bare er så smart som studiematerialet du gir den. Den finner emner og svarer godt innenfor materialet, men så fort du vil snakke om noe som er litt utenfor, men fortsatt relevant, kan den ikke det, fordi den ikke henter ny informasjon fra nettet. Modellen vi brukte (GPT-4o mini) har kunnskap fram til 2023. Det er mer enn godt nok for det meste, men nyheter fra de siste dagene vet den ikke om med mindre du laster dem opp selv. Jeg har skrevet ned mange ideer til en versjon 2, blant annet en knapp som lar KI-en hente informasjon fra nettet med kildekritikk (PRD §7.2). Med tid til en V2 kunne appen blitt enda bedre.

### 7.3 Anbefalinger

Havner du på Høgskolen i Molde, vil jeg anbefale faget Programmering med KI. Jeg vil også anbefale andre å bruke det samme rammeverket som oss, fordi vi fikk så god erfaring og arbeidsflyt med det. Kunnskapen vi fikk er verdifull å ta med videre. Ellers vil vi trekke fram det som fungerte for oss: skriv en sesjonslogg etter hver økt, la egne reviewer-agenter sjekke koden, ha en mock-modus for alle KI-kall, og hold `.env` og nøkler utenfor repoet.

### 7.4 Personlig refleksjon (individuelt)

**Cristoffer Mathias Kanestrøm:**  
Jeg har tidligere vært i tilfeldige grupper med folk som studerer på nett ved høyskolen. Der tok det alltid lang tid å komme i gang, og kontakten noen ganger forsvant helt fordi det ble for mye styr å få det på plass. Derfor betydde det mye at jeg kjente Ihor fra før og visste at han var en grei og oppegående person å samarbeide med.

Jeg synes faget har vært artig og interessant. Det har vært en del avlyste og flyttede timer. For meg har det gått greit, men jeg har hørt at mange andre har slitt med å sjonglere timene med jobb. Det har vært dager der jeg har reist en time til skolen og så funnet ut at det ikke var noen fysisk time, eller at timen var flyttet til dagen etter. Det er litt kjipt, men da tar jeg det ofte online, og det fungerer greit.

Prosjektet og KI-delen har vært lærerik, og faget har vært verdt tiden. Vi har faktisk fullført et program som er så godt som ferdig. Som med alle programmer kan det alltid utvikles og bli bedre, men det kan leveres i den tilstanden det er i nå. Jeg har lært å koble på API-er, å holde sensitive ting utenfor Git og å sørge for at sikkerheten er på plass. Jeg har også lært forskjellige skills i Claude og mange små nøkkelkunnskaper som gjør livet enklere og gir et best mulig resultat. Generell bruk av KI og beste praksis er gull å ha med videre.

Det har ikke vært så mye behov for at jeg skriver kode selv. Men å få ting på plass, ha oversikten, teste og godkjenne er også en del av apputvikling. Det har vært god som gull.

**Ihor Voloshyn:**
**Ihor Voloshyn:**  
Før dette prosjektet hadde jeg aldri jobbet med et ordentlig programmeringsprosjekt i denne størrelsen. Jeg hadde laget noen mindre tjenester og oppgaver tidligere, men aldri vært med på å utvikle en hel applikasjon fra planlegging til ferdig produkt. Derfor var dette en ny erfaring for meg.

Det som overrasket meg mest, var at jeg ikke opplevde prosjektet som så vanskelig eller overveldende som jeg kanskje hadde forventet. Jeg kombinerte faget med andre fag og jobb samtidig, men følte likevel at det gikk greit. Vi brukte mange forskjellige verktøy, tjenester og arbeidsmetoder, blant annet BMAD, Git, GitHub, branches, Supabase, Docker og forskjellige KI-verktøy. Selv om mye av dette var nytt for meg, følte jeg ikke at mengden ble for stor. I stedet fikk jeg mye erfaring med hvordan forskjellige deler av et større prosjekt henger sammen.

Jeg føler også at jeg ikke bare har utviklet programmerings- og logikkferdigheter, men også ferdigheter innen prosjektarbeid og samarbeid. Å jobbe sammen med Cristoffer ga meg en bedre forståelse av hvordan det faktisk kan være å jobbe i et team: hvordan beslutninger tas, hvor viktig kommunikasjon er, hvordan man fordeler ansvar, og hvordan små misforståelser mellom personer også kan påvirke selve prosjektet.

Etter dette prosjektet ser jeg også annerledes på programmering. Før kunne det virke som noe veldig komplisert, der man måtte kunne alt om hvert språk, rammeverk og teknologi før man kunne lage noe ordentlig. Nå føler jeg at det viktigste er å forstå hvordan systemene fungerer, kunne tenke logisk og være god til problemløsning. Verktøy som Claude Code kan gjøre mye av det repetitive arbeidet, mens vi kan bruke mer tid på vurderinger, kvalitet og kritisk tenkning.

Etter prosjektet og faget Programmering med KI føler jeg meg derfor mye tryggere på hva jeg kan gjøre videre. Jeg har fått mer selvtillit både når det gjelder programmering og det å delta i større utviklingsprosjekter.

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

**Ordantall:** ca. 5 525 ord
