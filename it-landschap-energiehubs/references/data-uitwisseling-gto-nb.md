# Data-uitwisseling tussen GTO en netbeheerder

Activiteiten waarin de groep met een groepstransportovereenkomst (GTO) en de netbeheerder (NB) gegevens uitwisselen.

## 2.1 Lever de lijst met beoogde deelnemers aan (`adh`)

Hoofdactiviteit: Analyseer netsituatie en haalbaarheid · Pagina: https://energiehubs.nl/digitaal/it-landschap/analyseren-netsituatie-en-haalbaarheid/lever-lijst-beoogde-deelnemers

- **Welke data:** Lijst met EANs van GTO deelnemers.
- **Richting:** van GTO naar NB.
- **IT-component:** Lijst met EAN codes.
- **Commitment:** vrij formaat.

## 2.2 Lever de nettopologie en de lokale congestiesituatie aan (`bnt`)

Hoofdactiviteit: Analyseer netsituatie en haalbaarheid · Pagina: https://energiehubs.nl/digitaal/it-landschap/analyseren-netsituatie-en-haalbaarheid/lever-nettopologie-lokale-congestiesituatie

- **Welke data:** Nettopologie van de lokale situatie + welke partijen zitten achter welke transformator (wie zijn netburen ofwel welke partijen kunnen een GTO vormen).
- **Richting:** van NB naar GTO.
- **IT-component:** Ontwerp in gestandaardiseerd ontwerpformaat (CIM-GMES of ESDL).
- **Commitment:** voorkeursformaat.

## 2.4 Lever de toekomstplannen voor het energienet aan (`anp`)

Hoofdactiviteit: Analyseer netsituatie en haalbaarheid · Pagina: https://energiehubs.nl/digitaal/it-landschap/analyseren-netsituatie-en-haalbaarheid/lever-toekomstplannen-energienet

- **Welke data:** Planning met betrekking tot het oplossen van de congestie + (indien relevant) planning met betrekking tot andere werken aan het net.
- **Richting:** van NB naar GTO.
- **IT-component:** Ontwerp in gestandaardiseerd ontwerpformaat (CIM-GMES of ESDL).
- **Commitment:** verplicht ontwerpformaat.

## 3.12 Dien het ontwerpvoorstel in bij de netbeheerder (`ion`)

Hoofdactiviteit: Maak ontwerp en stel vast · Pagina: https://energiehubs.nl/digitaal/it-landschap/maken-en-vaststellen-ontwerp/dien-ontwerpvoorstel-netbeheerder

- **Welke data:** Historische meetdata, regelbare assets, deelnemers, subgroepen (met deellimieten), aansturing assets, etc.
- **Richting:** van GTO naar NB.
- **IT-component:** Ontwerp template.
- **Commitment:** verplicht ontwerpformaat.

## 3.13 Toets het ontwerp met een inpassingstoets en koppel terug (`boi`)

Hoofdactiviteit: Maak ontwerp en stel vast · Pagina: https://energiehubs.nl/digitaal/it-landschap/maken-en-vaststellen-ontwerp/toets-ontwerp-inpassingstoets-koppel-terug

- **Welke data:** Resultaat inpassingstoets, (deel)limieten.
- **Richting:** van NB naar GTO.
- **IT-component:** in GTO aanbod.
- **Commitment:** GTO.

## 5.3 Deel de goedgekeurde uitbreidingsplannen met de netbeheerder (`cgu`)

Hoofdactiviteit: Pas het ontwerp aan · Pagina: https://energiehubs.nl/digitaal/it-landschap/aanpassen-ontwerp/deel-goedgekeurde-uitbreidingsplannen-netbeheerder

- **Welke data:** Aanvraag voor aanpassing van het GTV + Toekomstig verwacht energieverbruik en/of profiel + Nieuwe deelnemers + Nieuwe regelbare assets en andere ontwerpzaken.
- **Richting:** van GTO naar NB.
- **IT-component:** Template voor uitbreidingsaanvraag, ontwerp voor en na met delta markering.
- **Commitment:** verplicht.

## 5.4 Toets de uitbreidingsplannen en koppel het resultaat terug (`twv`)

Hoofdactiviteit: Pas het ontwerp aan · Pagina: https://energiehubs.nl/digitaal/it-landschap/aanpassen-ontwerp/toets-uitbreidingsplannen-koppel-resultaat-terug

- **Welke data:** Aangepaste (deel) limieten, aangepast contract.
- **Richting:** van NB naar GTO.
- **IT-component:** Ontwerp in gestandaardiseerd ontwerpformaat (CIM-GMES of ESDL) met revisiemarkering.
- **Commitment:** GTO.

## 8.1 Voer het inbedrijfnameprotocol uit en bespreek de resultaten (`dip`)

Hoofdactiviteit: Oplevering en inbedrijfname · Pagina: https://energiehubs.nl/digitaal/it-landschap/opleveren-en-in-bedrijf-nemen/voer-inbedrijfnameprotocol-bespreek-resultaten

- **Welke data:** o.a. Meetdata, CEMS ontwerp, hub ontwerp.
- **Richting:** van GTO naar NB.
- **IT-component:** hub en EMS ontwerp in gestandaardiseerd ontwerpformaat (CIM-GMES of ESDL).
- **Commitment:** verplicht ontwerpformaat.

## 10.7 Voer periodiek het beheerprotocol uit en deel de meetdata (`ubp`)

Hoofdactiviteit: Beheer gebruik en financiën · Pagina: https://energiehubs.nl/digitaal/it-landschap/beheren-gebruik-en-financien/voer-periodiek-beheerprotocol-deel-meetdata

- **Welke data:** Meetdata.
- **Richting:** van GTO naar NB.
- **IT-component:** nog te bepalen.
- **Commitment:** nog te bepalen.

## 10.8 Controleer periodiek het beheerprotocol en koppel terug (`cbp`)

Hoofdactiviteit: Beheer gebruik en financiën · Pagina: https://energiehubs.nl/digitaal/it-landschap/beheren-gebruik-en-financien/controleer-periodiek-beheerprotocol-koppel-terug

- **Welke data:** Analyse, overschrijdingen, consequenties.
- **Richting:** van NB naar GTO.
- **IT-component:** Rapportage template.
- **Commitment:** verplicht.

## 10.10 Stel de financiële afrekening voor de groep op (`vah`)

Hoofdactiviteit: Beheer gebruik en financiën · Pagina: https://energiehubs.nl/digitaal/it-landschap/beheren-gebruik-en-financien/stel-financiele-afrekening-groep

- **Welke data:** Collectieve factuur.
- **Richting:** van NB naar GTO.
- **IT-component:** Collectieve factuur.
- **Commitment:** verplicht.
