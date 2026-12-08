# Hoofdactiviteit 8 · Oplevering en inbedrijfname

Fase: Realiseren · Pagina: https://energiehubs.nl/digitaal/it-landschap/opleveren-en-in-bedrijf-nemen

**Doel:** Voer het inbedrijfnameprotocol uit, accepteer het CEMS en bevestig de start van de energiehub.

In deze stap gaat de energiehub van start. De operator voert het inbedrijfnameprotocol uit en bespreekt de resultaten met de netbeheerder. Daarna wordt het CEMS geaccepteerd en bevestigen het collectief en de netbeheerder de start van de exploitatie en het contract.

## Activiteiten

| Nr | Code | Activiteit | Wie |
| --- | --- | --- | --- |
| 8.1 | `dip` | Voer het inbedrijfnameprotocol uit en bespreek de resultaten | operator |
| 8.2 | `bac` | Bevestig de acceptatie van het CEMS | technische hub beheerder |
| 8.3 | `bse` | Bevestig de start van de exploitatie van de energiehub | collectief |
| 8.4 | `bsc` | Bevestig de start van het energiehub-contract | netbeheerder |

### 8.1 Voer het inbedrijfnameprotocol uit en bespreek de resultaten (`dip`)

Wie: operator · Aspect: NB · Labels: B3 IBP · Pagina: https://energiehubs.nl/digitaal/it-landschap/opleveren-en-in-bedrijf-nemen/voer-inbedrijfnameprotocol-bespreek-resultaten

De operator doorloopt het inbedrijfnameprotocol (IBP) om te controleren of de hub goed werkt. De resultaten worden met de netbeheerder besproken. Deel hiervoor onder meer de meetdata en het CEMS- en hubontwerp, in een gestandaardiseerd ontwerpformaat zoals CIM-GMES of ESDL.

##### Data-uitwisseling tussen GTO en netbeheerder

- **Welke data:** o.a. Meetdata, CEMS ontwerp, hub ontwerp.
- **Richting:** van GTO naar NB.
- **IT-component:** hub en EMS ontwerp in gestandaardiseerd ontwerpformaat (CIM-GMES of ESDL).
- **Commitment:** verplicht ontwerpformaat.

#### Relevante hulpmiddelen

- De operator moet hiervoor [IBP](https://energiehubs.nl/digitaal/tools/ibp) gebruiken.

**Positie** · Voorgaande stap: `ics` (7.6 Installeer de CEMS-software met de regelstrategie), `ich` (7.7 Installeer de CEMS-hardware) · Volgende stap: `bac` (8.2 Bevestig de acceptatie van het CEMS), `bse` (8.3 Bevestig de start van de exploitatie van de energiehub)

### 8.2 Bevestig de acceptatie van het CEMS (`bac`)

Wie: technische hub beheerder · Aspect: PP · Labels: a3 cems hub · Pagina: https://energiehubs.nl/digitaal/it-landschap/opleveren-en-in-bedrijf-nemen/bevestig-acceptatie-cems

De technische hub-beheerder bevestigt dat het CEMS voldoet en geaccepteerd is. Dit is het teken dat het systeem klaar is voor gebruik. Hierna kan de exploitatie starten.

**Positie** · Voorgaande stap: `dip` (8.1 Voer het inbedrijfnameprotocol uit en bespreek de resultaten) · Volgende stap: `bse` (8.3 Bevestig de start van de exploitatie van de energiehub), `ubp` (10.7 Voer periodiek het beheerprotocol uit en deel de meetdata), `cbp` (10.8 Controleer periodiek het beheerprotocol en koppel terug)

### 8.3 Bevestig de start van de exploitatie van de energiehub (`bse`)

Wie: collectief · Aspect: PP · Labels: A3 CEMS HUB · Pagina: https://energiehubs.nl/digitaal/it-landschap/opleveren-en-in-bedrijf-nemen/bevestig-start-exploitatie-energiehub

Het collectief bevestigt dat de energiehub in exploitatie gaat. Vanaf dit moment draait de hub echt. Veel van de volgende stappen horen bij de dagelijkse werking.

#### Relevante hulpmiddelen

- Het collectief kan hiervoor [IBP](https://energiehubs.nl/digitaal/tools/ibp) gebruiken.

**Positie** · Voorgaande stap: `dip` (8.1 Voer het inbedrijfnameprotocol uit en bespreek de resultaten), `bac` (8.2 Bevestig de acceptatie van het CEMS) · Volgende stap: `bsc` (8.4 Bevestig de start van het energiehub-contract), `beh` (9.2 Bewaak het functioneren van de systemen van de energiehub), `bec` (9.3 Bewaak het functioneren van het CEMS), `ebd` (9.4 Escaleer zo nodig naar de deelnemers), `ebn` (9.5 Escaleer zo nodig naar de netbeheerder), `crc` (9.6 Regel continu het collectieve energiesysteem), `crl` (9.7 Regel continu het lokale energiesysteem van de deelnemer), `uhm` (9.8 Lees continu de hoofdmeters uit), `oaf` (9.9 Stem de onbalans af met de BSP), `dca` (9.10 Geef signalen door tussen het CEMS en de lokale assets), `gdd` (10.1 Maak het day-ahead-draaiplan), `vdd` (10.2 Stel het day-ahead-draaiplan vast), `idd` (10.3 Voer het day-ahead-draaiplan uit), `iod` (10.4 Voer de onbalansmarkt-acties uit het draaiplan uit), `ihm` (10.5 Voer de handelsmarkt-acties uit), `vae` (10.9 Stel de energieafrekening voor de deelnemer op), `vaf` (10.11 Stel de afrekening van de voorfinanciering vast), `vad` (10.12 Stel de verrekening met de deelnemers vast), `whs` (11.3 Stel wijzigingen voor vanuit de werking van de hub-software), `who` (11.4 Stel wijzigingen voor vanuit onderhoud aan de hub-hardware), `whw` (11.5 Stel wijzigingen voor vanuit nieuwe wet- en regelgeving), `whd` (11.6 Stel wijzigingen voor vanuit de eigen bedrijfsvoering), `and` (11.8 Verwerk de aanmelding van een nieuwe deelnemer), `abd` (11.9 Verwerk de afmelding van een bestaande deelnemer)

### 8.4 Bevestig de start van het energiehub-contract (`bsc`)

Wie: netbeheerder · Aspect: NB · Labels: C.6.2.1, B3 IBP · Pagina: https://energiehubs.nl/digitaal/it-landschap/opleveren-en-in-bedrijf-nemen/bevestig-start-energiehub-contract

De netbeheerder bevestigt dat het contract voor de hub ingaat. Dit gebeurt meestal per mail of telefoon. Vanaf nu gelden de gemaakte afspraken over transport en capaciteit.

#### Relevante hulpmiddelen

- De netbeheerder moet hiervoor [IBP](https://energiehubs.nl/digitaal/tools/ibp) gebruiken.

**Positie** · Voorgaande stap: `bse` (8.3 Bevestig de start van de exploitatie van de energiehub) · Volgende stap: `bnh` (9.11 Bewaak de netveiligheid van het netdeel van de hub), `bcg` (10.6 Bewaak de contractgrenzen en behandel overschrijdingen), `vah` (10.10 Stel de financiële afrekening voor de groep op), `whn` (11.7 Stel wijzigingen voor vanuit het netbeheer)
