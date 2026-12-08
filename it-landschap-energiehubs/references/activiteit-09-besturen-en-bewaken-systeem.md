# Hoofdactiviteit 9 · Bestuur en bewaak het systeem

Fase: Exploiteren · Pagina: https://energiehubs.nl/digitaal/it-landschap/besturen-en-bewaken-systeem

**Doel:** Laat het systeem doorlopend regelen en bewaken, en schakel zo nodig deelnemers of de netbeheerder in.

In deze stap draait de energiehub. Het CEMS en de EMS'en regelen het energiesysteem doorlopend, en de operator bewaakt de systemen en schakelt zo nodig deelnemers of de netbeheerder in. De netbeheerder bewaakt de veiligheid van het net.

## Activiteiten

| Nr | Code | Activiteit | Wie |
| --- | --- | --- | --- |
| 9.1 | `bvr` | Bepaal de verantwoordelijkheden en rollen in de exploitatie | collectief |
| 9.2 | `beh` | Bewaak het functioneren van de systemen van de energiehub | operator |
| 9.3 | `bec` | Bewaak het functioneren van het CEMS | operator |
| 9.4 | `ebd` | Escaleer zo nodig naar de deelnemers | operator |
| 9.5 | `ebn` | Escaleer zo nodig naar de netbeheerder | operator |
| 9.6 | `crc` | Regel continu het collectieve energiesysteem | CEMS |
| 9.7 | `crl` | Regel continu het lokale energiesysteem van de deelnemer | EMS |
| 9.8 | `uhm` | Lees continu de hoofdmeters uit | EMS |
| 9.9 | `oaf` | Stem de onbalans af met de BSP | CEMS |
| 9.10 | `dca` | Geef signalen door tussen het CEMS en de lokale assets | gateway |
| 9.11 | `bnh` | Bewaak de netveiligheid van het netdeel van de hub | netbeheerder |

### 9.1 Bepaal de verantwoordelijkheden en rollen in de exploitatie (`bvr`)

Wie: collectief · Aspect: PP · Labels: A3 CEMS HUB · Pagina: https://energiehubs.nl/digitaal/it-landschap/besturen-en-bewaken-systeem/bepaal-verantwoordelijkheden-rollen-exploitatie

Het collectief legt vast wie tijdens de exploitatie welke verantwoordelijkheid heeft. Zo is duidelijk wie de hub bewaakt, wie ingrijpt en wie contact houdt met de netbeheerder. Dit voorkomt onduidelijkheid als er iets gebeurt.

**Positie** · Voorgaande stap: `geen` · Volgende stap: `geen`

### 9.2 Bewaak het functioneren van de systemen van de energiehub (`beh`)

Wie: operator · Aspect: PP · Labels: A3 CEMS HUB, ADE4.3.1 res · Pagina: https://energiehubs.nl/digitaal/it-landschap/besturen-en-bewaken-systeem/bewaak-functioneren-systemen-energiehub

Tijdens de exploitatie houdt de operator in de gaten of de systemen van de hub goed functioneren. Zo worden problemen vroeg opgemerkt. Dit gebeurt doorlopend.

#### Relevante hulpmiddelen

- De operator moet hiervoor [BHP](https://energiehubs.nl/digitaal/tools/bhp) gebruiken.

**Positie** · Voorgaande stap: `bse` (8.3 Bevestig de start van de exploitatie van de energiehub) · Volgende stap: `geen`

### 9.3 Bewaak het functioneren van het CEMS (`bec`)

Wie: operator · Aspect: SW · Labels: A3 CEMS HUB, ADE4.3.1 res · Pagina: https://energiehubs.nl/digitaal/it-landschap/besturen-en-bewaken-systeem/bewaak-functioneren-cems

De operator houdt doorlopend in de gaten of het CEMS goed werkt. Dat is het systeem dat de hub aanstuurt, dus goede werking is belangrijk. Bij afwijkingen kan de operator ingrijpen.

#### Relevante hulpmiddelen

- Hiervoor is nog geen IT bouwblok beschikbaar/gekozen.

**Positie** · Voorgaande stap: `bse` (8.3 Bevestig de start van de exploitatie van de energiehub) · Volgende stap: `geen`

### 9.4 Escaleer zo nodig naar de deelnemers (`ebd`)

Wie: operator · Aspect: PP · Labels: A3 CEMS HUB, ADE3.1.1 apps · Pagina: https://energiehubs.nl/digitaal/it-landschap/besturen-en-bewaken-systeem/escaleer-zo-nodig-deelnemers

Als de bewaking daarom vraagt, schakelt de operator de betrokken deelnemer in. Zo wordt een probleem bij de bron aangepakt. Dit hoort bij de dagelijkse opvolging.

#### Relevante hulpmiddelen

- Hiervoor is nog geen IT bouwblok beschikbaar/gekozen.

**Positie** · Voorgaande stap: `bse` (8.3 Bevestig de start van de exploitatie van de energiehub) · Volgende stap: `geen`

### 9.5 Escaleer zo nodig naar de netbeheerder (`ebn`)

Wie: operator · Aspect: NB · Labels: B3 IBP · Pagina: https://energiehubs.nl/digitaal/it-landschap/besturen-en-bewaken-systeem/escaleer-zo-nodig-netbeheerder

Als een probleem het net raakt, schakelt de operator de netbeheerder in. Zo werken de hub en de netbeheerder samen aan een oplossing. Dit hoort bij de dagelijkse opvolging.

#### Relevante hulpmiddelen

- De operator moet hiervoor [BHP](https://energiehubs.nl/digitaal/tools/bhp) gebruiken.

**Positie** · Voorgaande stap: `bse` (8.3 Bevestig de start van de exploitatie van de energiehub) · Volgende stap: `geen`

### 9.6 Regel continu het collectieve energiesysteem (`crc`)

Wie: CEMS · Aspect: SW · Labels: A3 CEMS HUB · Pagina: https://energiehubs.nl/digitaal/it-landschap/besturen-en-bewaken-systeem/regel-continu-collectieve-energiesysteem

Het CEMS stuurt doorlopend het gezamenlijke energiesysteem van de hub aan. Het stemt opwek, verbruik en opslag op elkaar af binnen de afgesproken grenzen. Dit gebeurt automatisch.

#### Relevante hulpmiddelen

- Het CEMS gebruikt hiervoor bij voorkeur [OpenADR3](https://energiehubs.nl/digitaal/tools/openadr3).

**Positie** · Voorgaande stap: `bse` (8.3 Bevestig de start van de exploitatie van de energiehub) · Volgende stap: `geen`

### 9.7 Regel continu het lokale energiesysteem van de deelnemer (`crl`)

Wie: EMS · Aspect: SW · Labels: A3 CEMS HUB, ADE4.1.1 flex · Pagina: https://energiehubs.nl/digitaal/it-landschap/besturen-en-bewaken-systeem/regel-continu-lokale-energiesysteem-deelnemer

Het EMS stuurt doorlopend de installaties van een deelnemer aan. Het werkt daarbij samen met het CEMS van de hub. Zo sluit het lokale systeem aan op het collectieve plan.

#### Relevante hulpmiddelen

- Het EMS gebruikt hiervoor bij voorkeur [S2](https://energiehubs.nl/digitaal/tools/s2).
- Het EMS gebruikt hiervoor bij voorkeur [OCPP](https://energiehubs.nl/digitaal/tools/ocpp).
- Het EMS gebruikt hiervoor bij voorkeur [OPC-UA](https://energiehubs.nl/digitaal/tools/opc-ua).
- Het EMS kan hiervoor [ModBus](https://energiehubs.nl/digitaal/tools/modbus) gebruiken.
- Het EMS kan hiervoor [Matter](https://energiehubs.nl/digitaal/tools/matter) gebruiken.
- Het EMS kan hiervoor [EEBus](https://energiehubs.nl/digitaal/tools/eebus) gebruiken.

**Positie** · Voorgaande stap: `bse` (8.3 Bevestig de start van de exploitatie van de energiehub) · Volgende stap: `geen`

### 9.8 Lees continu de hoofdmeters uit (`uhm`)

Wie: EMS · Pagina: https://energiehubs.nl/digitaal/it-landschap/besturen-en-bewaken-systeem/lees-continu-hoofdmeters

Het EMS leest de hoofdmeters continu uit. Zo zijn de actuele meetgegevens steeds beschikbaar. Deze gegevens zijn nodig om te sturen en te bewaken.

#### Relevante hulpmiddelen

- Het EMS gebruikt hiervoor bij voorkeur [ModBus](https://energiehubs.nl/digitaal/tools/modbus).

**Positie** · Voorgaande stap: `bse` (8.3 Bevestig de start van de exploitatie van de energiehub) · Volgende stap: `geen`

### 9.9 Stem de onbalans af met de BSP (`oaf`)

Wie: CEMS · Aspect: NB · Labels: A3 CEMS HUB · Pagina: https://energiehubs.nl/digitaal/it-landschap/besturen-en-bewaken-systeem/stem-onbalans-af-bsp

Het CEMS stemt de onbalans van de hub af met de balanceringsdienstverlener (BSP). De prognoses hiervoor lopen via de standaardroute van de T-prognose. Zo blijft de hub in balans met de markt en het net.

#### Relevante hulpmiddelen

- Hiervoor is nog geen IT bouwblok beschikbaar/gekozen.

**Positie** · Voorgaande stap: `bse` (8.3 Bevestig de start van de exploitatie van de energiehub) · Volgende stap: `geen`

### 9.10 Geef signalen door tussen het CEMS en de lokale assets (`dca`)

Wie: gateway · Aspect: SW · Labels: A3 CEMS HUB · Pagina: https://energiehubs.nl/digitaal/it-landschap/besturen-en-bewaken-systeem/geef-signalen-tussen-cems-lokale-assets

De gateway vormt de schakel tussen het CEMS en de lokale assets. Het geeft de stuursignalen door en stuurt de gegevens van de assets terug. Zo werken het centrale en het lokale systeem samen.

#### Relevante hulpmiddelen

- De gateway gebruikt hiervoor bij voorkeur [S2](https://energiehubs.nl/digitaal/tools/s2).
- De gateway gebruikt hiervoor bij voorkeur [OCPP](https://energiehubs.nl/digitaal/tools/ocpp).
- De gateway gebruikt hiervoor bij voorkeur [OPC-UA](https://energiehubs.nl/digitaal/tools/opc-ua).
- De gateway kan hiervoor [ModBus](https://energiehubs.nl/digitaal/tools/modbus) gebruiken.
- De gateway kan hiervoor [Matter](https://energiehubs.nl/digitaal/tools/matter) gebruiken.
- De gateway kan hiervoor [EEBus](https://energiehubs.nl/digitaal/tools/eebus) gebruiken.

**Positie** · Voorgaande stap: `bse` (8.3 Bevestig de start van de exploitatie van de energiehub) · Volgende stap: `geen`

### 9.11 Bewaak de netveiligheid van het netdeel van de hub (`bnh`)

Wie: netbeheerder · Aspect: NB · Labels: C.2.1.2, A2 CEMS NB · Pagina: https://energiehubs.nl/digitaal/it-landschap/besturen-en-bewaken-systeem/bewaak-netveiligheid-netdeel-hub

De netbeheerder houdt de veiligheid in de gaten van het deel van het net waarop de hub zit. Hiervoor gebruikt de netbeheerder standaardmiddelen, waaronder de Realtime Interface (RTI). Zo blijft het net betrouwbaar.

#### Relevante hulpmiddelen

- De netbeheerder moet hiervoor [BHP](https://energiehubs.nl/digitaal/tools/bhp) gebruiken.

**Positie** · Voorgaande stap: `bsc` (8.4 Bevestig de start van het energiehub-contract) · Volgende stap: `geen`
