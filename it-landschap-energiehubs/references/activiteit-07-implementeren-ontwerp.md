# Hoofdactiviteit 7 · Implementeer ontwerp

Fase: Realiseren · Pagina: https://energiehubs.nl/digitaal/it-landschap/implementeren-ontwerp

**Doel:** Pas de meters aan, plaats de assets en installeer de lokale sturing en het CEMS.

In deze stap wordt het ontwerp gebouwd. De meters worden aangepast, de benodigde assets geplaatst en de lokale sturing en het CEMS geïnstalleerd. Ook wordt het contract verwerkt in GOPACS.

## Activiteiten

| Nr | Code | Activiteit | Wie |
| --- | --- | --- | --- |
| 7.1 | `bmm` | Bestel de meteraanpassingen bij het meetbedrijf | deelnemer |
| 7.2 | `imm` | Voer de meteraanpassingen uit of vervang de meter | meetbedrijf |
| 7.3 | `mac` | Sluit de hoofdmeters aan op het EMS of de gateways | installateur |
| 7.4 | `ixa` | Plaats de benodigde extra assets | installateur |
| 7.5 | `ils` | Installeer de lokale sturingsoplossing bij elke deelnemer | deelnemer of installateur of CEMS leverancier |
| 7.6 | `ics` | Installeer de CEMS-software met de regelstrategie | CEMS leverancier |
| 7.7 | `ich` | Installeer de CEMS-hardware | CEMS leverancier |
| 7.8 | `ccg` | Verwerk het contract in GOPACS | operator |
| 7.9 | `isw` | Voer de benodigde softwarewijzigingen door | CEMS leverancier |
| 7.10 | `ihw` | Voer de benodigde hardwarewijzigingen door | installateur |

### 7.1 Bestel de meteraanpassingen bij het meetbedrijf (`bmm`)

Wie: deelnemer · Aspect: HW · Labels: ADE1.1.4 ontw · Pagina: https://energiehubs.nl/digitaal/it-landschap/implementeren-ontwerp/bestel-meteraanpassingen-meetbedrijf

De deelnemer geeft de aanpassingen aan de meter door aan het meetbedrijf. Dit is nodig om straks de juiste gegevens uit te lezen. Zo staat de meting klaar voor de hub.

#### Relevante hulpmiddelen

- Hiervoor is nog geen IT bouwblok beschikbaar/gekozen.

**Positie** · Voorgaande stap: `bam` (3.15 Bepaal de benodigde aanpassingen aan de meters) · Volgende stap: `imm` (7.2 Voer de meteraanpassingen uit of vervang de meter)

### 7.2 Voer de meteraanpassingen uit of vervang de meter (`imm`)

Wie: meetbedrijf · Aspect: HW · Labels: A3 CEMS HUB · Pagina: https://energiehubs.nl/digitaal/it-landschap/implementeren-ontwerp/voer-meteraanpassingen-vervang-meter

Het meetbedrijf past de meters aan of vervangt ze waar nodig. Daarna leveren de meters de gegevens die de hub nodig heeft. Dit is een voorwaarde voor de aansturing.

#### Relevante hulpmiddelen

- Het meetbedrijf gebruikt hiervoor bij voorkeur [CIM GMES](https://energiehubs.nl/digitaal/tools/cim-gmes).

**Positie** · Voorgaande stap: `bmm` (7.1 Bestel de meteraanpassingen bij het meetbedrijf) · Volgende stap: `mac` (7.3 Sluit de hoofdmeters aan op het EMS of de gateways)

### 7.3 Sluit de hoofdmeters aan op het EMS of de gateways (`mac`)

Wie: installateur · Pagina: https://energiehubs.nl/digitaal/it-landschap/implementeren-ontwerp/sluit-hoofdmeters-ems-gateways

De installateur verbindt de hoofdmeters met het EMS of de gateways waar dat nodig is. Zo komen de meetgegevens op de juiste plek binnen. Dit maakt aansturing en bewaking mogelijk.

#### Relevante hulpmiddelen

- Hiervoor is nog geen IT bouwblok beschikbaar/gekozen.

**Positie** · Voorgaande stap: `imm` (7.2 Voer de meteraanpassingen uit of vervang de meter) · Volgende stap: `geen`

### 7.4 Plaats de benodigde extra assets (`ixa`)

Wie: installateur · Aspect: HW · Labels: A3 CEMS HUB, ADE4.1.1 flex · Pagina: https://energiehubs.nl/digitaal/it-landschap/implementeren-ontwerp/plaats-benodigde-extra-assets

De installateur bouwt de extra assets die in het ontwerp staan, zoals opslag of opwek. Gebruik het ontwerpformaat en de assetcatalogus, waarbij CIM voor de hand ligt. Zo wordt gebouwd wat is ontworpen.

#### Relevante hulpmiddelen

- De installateur gebruikt hiervoor bij voorkeur [CIM GMES](https://energiehubs.nl/digitaal/tools/cim-gmes).
- De installateur kan hiervoor [ESDL](https://energiehubs.nl/digitaal/tools/esdl) gebruiken.

**Positie** · Voorgaande stap: `bdo` (3.14 Stel het definitieve ontwerp vast) · Volgende stap: `geen`

### 7.5 Installeer de lokale sturingsoplossing bij elke deelnemer (`ils`)

Wie: deelnemer of installateur of CEMS leverancier · Aspect: HW · Labels: a3 cems hub, ade4.1.1 flex · Pagina: https://energiehubs.nl/digitaal/it-landschap/implementeren-ontwerp/installeer-lokale-sturingsoplossing-elke-deelnemer

Bij elke deelnemer wordt de lokale sturingsoplossing geplaatst, meestal een gateway. Dit kan de deelnemer, de installateur of de CEMS-leverancier doen. Het ontwerp wordt daarbij vertaald naar de werkelijk gebouwde situatie (as-built).

#### Relevante hulpmiddelen

- Hiervoor is nog geen IT bouwblok beschikbaar/gekozen.

**Positie** · Voorgaande stap: `bdo` (3.14 Stel het definitieve ontwerp vast), `scv` (4.4 Selecteer het gewenste CEMS-voorstel) · Volgende stap: `geen`

### 7.6 Installeer de CEMS-software met de regelstrategie (`ics`)

Wie: CEMS leverancier · Aspect: SW · Labels: A3 CEMS HUB, ADE4.1.1 flex · Pagina: https://energiehubs.nl/digitaal/it-landschap/implementeren-ontwerp/installeer-cems-software-regelstrategie

De CEMS-leverancier zet de software van het CEMS op, met de regelstrategie die in het ontwerp is bepaald. Het ontwerp wordt vertaald naar de werkelijke situatie (as-built). Zo stuurt het systeem straks de hub aan zoals bedoeld.

#### Relevante hulpmiddelen

- Hiervoor is nog geen IT bouwblok beschikbaar/gekozen.

**Positie** · Voorgaande stap: `bdo` (3.14 Stel het definitieve ontwerp vast), `scv` (4.4 Selecteer het gewenste CEMS-voorstel) · Volgende stap: `dip` (8.1 Voer het inbedrijfnameprotocol uit en bespreek de resultaten)

### 7.7 Installeer de CEMS-hardware (`ich`)

Wie: CEMS leverancier · Aspect: HW · Labels: A3 CEMS HUB · Pagina: https://energiehubs.nl/digitaal/it-landschap/implementeren-ontwerp/installeer-cems-hardware

De CEMS-leverancier plaatst de hardware die bij het CEMS hoort. Samen met de software vormt dit het werkende systeem. Hierna kan de hub in bedrijf worden genomen.

#### Relevante hulpmiddelen

- Hiervoor is nog geen IT bouwblok beschikbaar/gekozen.

**Positie** · Voorgaande stap: `bdo` (3.14 Stel het definitieve ontwerp vast), `scv` (4.4 Selecteer het gewenste CEMS-voorstel) · Volgende stap: `dip` (8.1 Voer het inbedrijfnameprotocol uit en bespreek de resultaten)

### 7.8 Verwerk het contract in GOPACS (`ccg`)

Wie: operator · Aspect: NB · Labels: A3 CEMS HUB · Pagina: https://energiehubs.nl/digitaal/it-landschap/implementeren-ontwerp/verwerk-contract-gopacs

De operator legt de afspraken vast in GOPACS, het platform waarmee flexibel vermogen wordt ingezet tegen congestie. Zo kan de hub straks meedoen op dit platform. Dit vraagt afstemming met GOPACS.

#### Relevante hulpmiddelen

- De operator moet hiervoor [GOPACS](https://energiehubs.nl/digitaal/tools/gopacs) gebruiken.

**Positie** · Voorgaande stap: `scc` (6.4 Contracteer de benodigde operatorspecialisaties) · Volgende stap: `geen`

### 7.9 Voer de benodigde softwarewijzigingen door (`isw`)

Wie: CEMS leverancier · Aspect: SW · Labels: a1 ontw · Pagina: https://energiehubs.nl/digitaal/it-landschap/implementeren-ontwerp/voer-benodigde-softwarewijzigingen

De CEMS-leverancier past de software aan volgens de goedgekeurde wijziging. Dit gebeurt via de eigen OTAP-straat, zodat wijzigingen eerst getest worden voordat ze live gaan. Zo blijft het systeem betrouwbaar.

**Positie** · Voorgaande stap: `bwv` (5.5 Beslis over de wijzigingsvoorstellen) · Volgende stap: `geen`

### 7.10 Voer de benodigde hardwarewijzigingen door (`ihw`)

Wie: installateur · Aspect: HW · Labels: A1 Ontw · Pagina: https://energiehubs.nl/digitaal/it-landschap/implementeren-ontwerp/voer-benodigde-hardwarewijzigingen

De installateur past de hardware aan volgens de goedgekeurde wijziging. Zo sluit de installatie weer aan op het bijgewerkte ontwerp. Hierna is de wijziging doorgevoerd.

**Positie** · Voorgaande stap: `bwv` (5.5 Beslis over de wijzigingsvoorstellen) · Volgende stap: `geen`
