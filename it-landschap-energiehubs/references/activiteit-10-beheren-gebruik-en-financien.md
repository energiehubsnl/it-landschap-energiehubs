# Hoofdactiviteit 10 · Beheer gebruik en financiën

Fase: Exploiteren · Pagina: https://energiehubs.nl/digitaal/it-landschap/beheren-gebruik-en-financien

**Doel:** Maak en voer de draaiplannen uit, bewaak de contractgrenzen en reken energie en kosten af.

In deze stap gaat het om het dagelijkse gebruik en de financiën. Het CEMS maakt draaiplannen die worden vastgesteld en uitgevoerd, en de netbeheerder bewaakt de contractgrenzen en het beheerprotocol. Daarnaast worden de energie en de kosten afgerekend en verrekend met de deelnemers.

## Activiteiten

| Nr | Code | Activiteit | Wie |
| --- | --- | --- | --- |
| 10.1 | `gdd` | Maak het day-ahead-draaiplan | CEMS |
| 10.2 | `vdd` | Stel het day-ahead-draaiplan vast | operator |
| 10.3 | `idd` | Voer het day-ahead-draaiplan uit | deelnemer of EMS |
| 10.4 | `iod` | Voer de onbalansmarkt-acties uit het draaiplan uit | operator |
| 10.5 | `ihm` | Voer de handelsmarkt-acties uit | operator |
| 10.6 | `bcg` | Bewaak de contractgrenzen en behandel overschrijdingen | netbeheerder |
| 10.7 | `ubp` | Voer periodiek het beheerprotocol uit en deel de meetdata | technische hub beheerder |
| 10.8 | `cbp` | Controleer periodiek het beheerprotocol en koppel terug | netbeheerder |
| 10.9 | `vae` | Stel de energieafrekening voor de deelnemer op | energieleverancier |
| 10.10 | `vah` | Stel de financiële afrekening voor de groep op | netbeheerder |
| 10.11 | `vaf` | Stel de afrekening van de voorfinanciering vast | financier |
| 10.12 | `vad` | Stel de verrekening met de deelnemers vast | operator |
| 10.13 | `bfe` | Bewaak de financiën van de energiehub | hub administrateur |

### 10.1 Maak het day-ahead-draaiplan (`gdd`)

Wie: CEMS · Aspect: SW · Labels: A3 CEMS HUB · Pagina: https://energiehubs.nl/digitaal/it-landschap/beheren-gebruik-en-financien/maak-day-ahead-draaiplan

Elke dag maakt het CEMS een draaiplan voor de volgende dag, het day-ahead-plan. Daarin staat hoe de assets naar verwachting worden ingezet. Dit plan is de basis voor de acties van de volgende dag.

#### Relevante hulpmiddelen

- Hiervoor is nog geen IT bouwblok beschikbaar/gekozen.

**Positie** · Voorgaande stap: `bse` (8.3 Bevestig de start van de exploitatie van de energiehub) · Volgende stap: `vdd` (10.2 Stel het day-ahead-draaiplan vast)

### 10.2 Stel het day-ahead-draaiplan vast (`vdd`)

Wie: operator · Aspect: PP · Labels: A3 CEMS HUB, ADE3.1.1 apps · Pagina: https://energiehubs.nl/digitaal/it-landschap/beheren-gebruik-en-financien/stel-day-ahead-draaiplan-vast

De operator controleert het door het CEMS gemaakte draaiplan en stelt het vast. Zo is er een akkoord voordat het plan wordt uitgevoerd. Dit gebeurt elke dag.

#### Relevante hulpmiddelen

- Hiervoor is nog geen IT bouwblok beschikbaar/gekozen.

**Positie** · Voorgaande stap: `bse` (8.3 Bevestig de start van de exploitatie van de energiehub), `gdd` (10.1 Maak het day-ahead-draaiplan) · Volgende stap: `idd` (10.3 Voer het day-ahead-draaiplan uit), `iod` (10.4 Voer de onbalansmarkt-acties uit het draaiplan uit), `ihm` (10.5 Voer de handelsmarkt-acties uit)

### 10.3 Voer het day-ahead-draaiplan uit (`idd`)

Wie: deelnemer of EMS · Aspect: SW · Labels: A3 CEMS HUB · Pagina: https://energiehubs.nl/digitaal/it-landschap/beheren-gebruik-en-financien/voer-day-ahead-draaiplan

De deelnemer of het EMS voert het vastgestelde draaiplan uit. Zo doen de lokale installaties wat er voor die dag is afgesproken. Dit gebeurt dagelijks.

#### Relevante hulpmiddelen

- Hiervoor is nog geen IT bouwblok beschikbaar/gekozen.

**Positie** · Voorgaande stap: `bse` (8.3 Bevestig de start van de exploitatie van de energiehub), `vdd` (10.2 Stel het day-ahead-draaiplan vast) · Volgende stap: `geen`

### 10.4 Voer de onbalansmarkt-acties uit het draaiplan uit (`iod`)

Wie: operator · Aspect: SW · Labels: A3 CEMS HUB, ADE3.1.1 apps · Pagina: https://energiehubs.nl/digitaal/it-landschap/beheren-gebruik-en-financien/voer-onbalansmarkt-acties-draaiplan

De operator voert de marktacties uit het draaiplan uit op de onbalansmarkt, in de rol van CSP of BSP. Zo verzilvert de hub de flexibiliteit die in het plan zit. Dit loopt onder meer via GOPACS.

#### Relevante hulpmiddelen

- Hiervoor is nog geen IT bouwblok beschikbaar/gekozen.

**Positie** · Voorgaande stap: `bse` (8.3 Bevestig de start van de exploitatie van de energiehub), `vdd` (10.2 Stel het day-ahead-draaiplan vast) · Volgende stap: `geen`

### 10.5 Voer de handelsmarkt-acties uit (`ihm`)

Wie: operator · Aspect: SW · Labels: A3 CEMS HUB, ADE3.1.1 apps · Pagina: https://energiehubs.nl/digitaal/it-landschap/beheren-gebruik-en-financien/voer-handelsmarkt-acties

De operator voert de geplande acties op de handelsmarkt uit. Zo koopt of verkoopt de hub energie op het juiste moment. Dit hoort bij de dagelijkse werking.

#### Relevante hulpmiddelen

- De operator kan hiervoor [EPEX](https://energiehubs.nl/digitaal/tools/epex) gebruiken.

**Positie** · Voorgaande stap: `bse` (8.3 Bevestig de start van de exploitatie van de energiehub), `vdd` (10.2 Stel het day-ahead-draaiplan vast) · Volgende stap: `geen`

### 10.6 Bewaak de contractgrenzen en behandel overschrijdingen (`bcg`)

Wie: netbeheerder · Aspect: NB · Labels: C1.4.1/2/3, B3 IBP · Pagina: https://energiehubs.nl/digitaal/it-landschap/beheren-gebruik-en-financien/bewaak-contractgrenzen-behandel-overschrijdingen

De netbeheerder controleert of de hub binnen de afgesproken grenzen blijft. Bij een overschrijding volgt het standaard overschrijdingsproces. Dit gebeurt periodiek, als onderdeel van de verificatie van de levering.

#### Relevante hulpmiddelen

- De netbeheerder moet hiervoor [BHP](https://energiehubs.nl/digitaal/tools/bhp) gebruiken.

**Positie** · Voorgaande stap: `bsc` (8.4 Bevestig de start van het energiehub-contract) · Volgende stap: `geen`

### 10.7 Voer periodiek het beheerprotocol uit en deel de meetdata (`ubp`)

Wie: technische hub beheerder · Aspect: PP · Labels: A2 CEMS NB, ADE4.3.1 res · Pagina: https://energiehubs.nl/digitaal/it-landschap/beheren-gebruik-en-financien/voer-periodiek-beheerprotocol-deel-meetdata

De technische hub-beheerder doorloopt periodiek het beheerprotocol (BHP) om te controleren of de hub goed blijft werken. De meetdata over die periode gaan naar de netbeheerder. Het formaat hiervoor wordt nog bepaald.

##### Data-uitwisseling tussen GTO en netbeheerder

- **Welke data:** Meetdata.
- **Richting:** van GTO naar NB.
- **IT-component:** nog te bepalen.
- **Commitment:** nog te bepalen.

#### Relevante hulpmiddelen

- Hiervoor is nog geen IT bouwblok beschikbaar/gekozen.

**Positie** · Voorgaande stap: `bac` (8.2 Bevestig de acceptatie van het CEMS) · Volgende stap: `geen`

### 10.8 Controleer periodiek het beheerprotocol en koppel terug (`cbp`)

Wie: netbeheerder · Aspect: NB · Labels: C.2.1.1/2, A2 CEMS NB, ADE4.3.1 res · Pagina: https://energiehubs.nl/digitaal/it-landschap/beheren-gebruik-en-financien/controleer-periodiek-beheerprotocol-koppel-terug

De netbeheerder controleert periodiek de uitvoering van het beheerprotocol. De bevindingen, met eventuele overschrijdingen en de gevolgen daarvan, gaan naar de operator, en bij een onrechtmatige overschrijding ook naar het collectief. De netbeheerder gebruikt hiervoor een rapportagetemplate.

##### Data-uitwisseling tussen GTO en netbeheerder

- **Welke data:** Analyse, overschrijdingen, consequenties.
- **Richting:** van NB naar GTO.
- **IT-component:** Rapportage template.
- **Commitment:** verplicht.

#### Relevante hulpmiddelen

- Hiervoor is nog geen IT bouwblok beschikbaar/gekozen.

**Positie** · Voorgaande stap: `bac` (8.2 Bevestig de acceptatie van het CEMS) · Volgende stap: `geen`

### 10.9 Stel de energieafrekening voor de deelnemer op (`vae`)

Wie: energieleverancier · Aspect: FIN · Labels: A3 CEMS HUB, ADE3.1.1 apps · Pagina: https://energiehubs.nl/digitaal/it-landschap/beheren-gebruik-en-financien/stel-energieafrekening-deelnemer

De energieleverancier maakt de afrekening voor de energie van een deelnemer. Dit loopt via het eigen energiecontract van de deelnemer. Het gebeurt periodiek.

#### Relevante hulpmiddelen

- Hiervoor is nog geen IT bouwblok beschikbaar/gekozen.

**Positie** · Voorgaande stap: `bse` (8.3 Bevestig de start van de exploitatie van de energiehub) · Volgende stap: `geen`

### 10.10 Stel de financiële afrekening voor de groep op (`vah`)

Wie: netbeheerder · Aspect: NB · Labels: C.1.3, A2 CEMS NB · Pagina: https://energiehubs.nl/digitaal/it-landschap/beheren-gebruik-en-financien/stel-financiele-afrekening-groep

De netbeheerder maakt de financiele afrekening voor de hele groep, in de vorm van een collectieve factuur. Die factuur gaat naar het collectief. Bij voorkeur gebeurt dit in een generiek e-factuurformaat, zodat het breed bruikbaar is.

##### Data-uitwisseling tussen GTO en netbeheerder

- **Welke data:** Collectieve factuur.
- **Richting:** van NB naar GTO.
- **IT-component:** Collectieve factuur.
- **Commitment:** verplicht.

#### Relevante hulpmiddelen

- Hiervoor is nog geen IT bouwblok beschikbaar/gekozen.

**Positie** · Voorgaande stap: `bsc` (8.4 Bevestig de start van het energiehub-contract) · Volgende stap: `geen`

### 10.11 Stel de afrekening van de voorfinanciering vast (`vaf`)

Wie: financier · Aspect: FIN · Pagina: https://energiehubs.nl/digitaal/it-landschap/beheren-gebruik-en-financien/stel-afrekening-voorfinanciering-vast

De financier rekent de voorfinanciering van de investering af. Zo wordt duidelijk hoe de financiering wordt terugbetaald. Dit gebeurt periodiek.

#### Relevante hulpmiddelen

- Hiervoor is nog geen IT bouwblok beschikbaar/gekozen.

**Positie** · Voorgaande stap: `bse` (8.3 Bevestig de start van de exploitatie van de energiehub) · Volgende stap: `geen`

### 10.12 Stel de verrekening met de deelnemers vast (`vad`)

Wie: operator · Aspect: FIN · Labels: ADE3.1.1 apps · Pagina: https://energiehubs.nl/digitaal/it-landschap/beheren-gebruik-en-financien/stel-verrekening-deelnemers-vast

De operator berekent hoe de kosten en opbrengsten over de deelnemers worden verdeeld. Hiervoor kan een verrekenmodel worden gebruikt. Zo krijgt elke deelnemer een eerlijk aandeel.

#### Relevante hulpmiddelen

- De operator gebruikt hiervoor bij voorkeur [Verrekenmodel](https://energiehubs.nl/digitaal/tools/verrekenmodel).
- Hiervoor is nog geen IT bouwblok beschikbaar/gekozen.

**Positie** · Voorgaande stap: `bse` (8.3 Bevestig de start van de exploitatie van de energiehub) · Volgende stap: `geen`

### 10.13 Bewaak de financiën van de energiehub (`bfe`)

Wie: hub administrateur · Aspect: FIN · Pagina: https://energiehubs.nl/digitaal/it-landschap/beheren-gebruik-en-financien/bewaak-financien-energiehub

De hub-administrateur houdt de financien van de hub in de gaten. Zo blijft het overzicht op inkomsten en uitgaven bewaard. Dit gebeurt doorlopend.

#### Relevante hulpmiddelen

- Hiervoor is nog geen IT bouwblok beschikbaar/gekozen.

**Positie** · Voorgaande stap: `sov` (6.2 Selecteer het gewenste operatorvoorstel) · Volgende stap: `geen`
