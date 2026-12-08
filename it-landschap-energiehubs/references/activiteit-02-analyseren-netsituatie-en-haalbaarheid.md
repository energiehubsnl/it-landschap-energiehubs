# Hoofdactiviteit 2 · Analyseer netsituatie en haalbaarheid

Fase: Verkennen · Pagina: https://energiehubs.nl/digitaal/it-landschap/analyseren-netsituatie-en-haalbaarheid

**Doel:** Breng de netsituatie in kaart en bepaal of de energiehub technisch en financieel haalbaar is.

In deze stap komt de netsituatie in beeld. De netbeheerder levert de nettopologie, de lokale congestiesituatie en de plannen voor het net aan. Daarmee bepaalt de procesregisseur of de energiehub technisch en financieel haalbaar is.

## Activiteiten

| Nr | Code | Activiteit | Wie |
| --- | --- | --- | --- |
| 2.1 | `adh` | Lever de lijst met beoogde deelnemers aan | netbeheerder |
| 2.2 | `bnt` | Lever de nettopologie en de lokale congestiesituatie aan | netbeheerder |
| 2.3 | `vnt` | Verzamel de netgegevens van achter en tussen de meters | procesregisseur |
| 2.4 | `anp` | Lever de toekomstplannen voor het energienet aan | netbeheerder |
| 2.5 | `bfh` | Bepaal de financiële haalbaarheid | procesregisseur |
| 2.6 | `bhh` | Beoordeel de haalbaarheid van de energiehub | procesregisseur |

### 2.1 Lever de lijst met beoogde deelnemers aan (`adh`)

Wie: netbeheerder · Aspect: NB · Labels: C.1.1.2, C.6.4.1, B2 Kader, ADE1.2 delen · Pagina: https://energiehubs.nl/digitaal/it-landschap/analyseren-netsituatie-en-haalbaarheid/lever-lijst-beoogde-deelnemers

Het collectief geeft door welke aansluitingen samen de energiehub willen vormen. Dat gebeurt met een lijst van EAN-codes, de unieke codes van de aansluitingen. De netbeheerder gebruikt deze lijst om de lokale netsituatie voor de groep te bekijken. Hier komt ook de term GTO langs: de groepstransportovereenkomst waarmee de deelnemers samen een afspraak met de netbeheerder maken.

##### Data-uitwisseling tussen GTO en netbeheerder

- **Welke data:** Lijst met EANs van GTO deelnemers.
- **Richting:** van GTO naar NB.
- **IT-component:** Lijst met EAN codes.
- **Commitment:** vrij formaat.

#### Relevante hulpmiddelen

- De netbeheerder moet hiervoor [energieprofiel formaat](https://energiehubs.nl/digitaal/tools/energieprofiel-formaat) gebruiken.

**Positie** · Voorgaande stap: `vgp` (1.7 Verzamel de groeiplannen van alle deelnemers) · Volgende stap: `bnt` (2.2 Lever de nettopologie en de lokale congestiesituatie aan)

### 2.2 Lever de nettopologie en de lokale congestiesituatie aan (`bnt`)

Wie: netbeheerder · Aspect: NB · Labels: C.1.1.2, C.6.4.1, B2 Kader, ADE1.2 delen · Pagina: https://energiehubs.nl/digitaal/it-landschap/analyseren-netsituatie-en-haalbaarheid/lever-nettopologie-lokale-congestiesituatie

De netbeheerder deelt hoe het net tussen de meters eruitziet en welke randvoorwaarden er gelden. Ook geeft de netbeheerder aan waar lokaal congestie speelt en welke partijen achter welke transformator zitten. Zo weet de groep wie de netburen zijn en samen een GTO kunnen vormen. De netbeheerder levert dit bij voorkeur in een gestandaardiseerd ontwerpformaat, zoals CIM-GMES of ESDL.

##### Data-uitwisseling tussen GTO en netbeheerder

- **Welke data:** Nettopologie van de lokale situatie + welke partijen zitten achter welke transformator (wie zijn netburen ofwel welke partijen kunnen een GTO vormen).
- **Richting:** van NB naar GTO.
- **IT-component:** Ontwerp in gestandaardiseerd ontwerpformaat (CIM-GMES of ESDL).
- **Commitment:** voorkeursformaat.

#### Relevante hulpmiddelen

- De netbeheerder gebruikt hiervoor bij voorkeur [CIM GMES](https://energiehubs.nl/digitaal/tools/cim-gmes).

**Positie** · Voorgaande stap: `adh` (2.1 Lever de lijst met beoogde deelnemers aan) · Volgende stap: `vnt` (2.3 Verzamel de netgegevens van achter en tussen de meters), `anp` (2.4 Lever de toekomstplannen voor het energienet aan), `bhh` (2.6 Beoordeel de haalbaarheid van de energiehub)

### 2.3 Verzamel de netgegevens van achter en tussen de meters (`vnt`)

Wie: procesregisseur · Aspect: SW · Labels: B1 Data, ADE4.1.1 flex · Pagina: https://energiehubs.nl/digitaal/it-landschap/analyseren-netsituatie-en-haalbaarheid/verzamel-netgegevens-achter-tussen-meters

De procesregisseur brengt de gegevens over het net achter en tussen de meters samen. Zo ontstaat een compleet beeld van de technische situatie. Dit vormt de basis voor het ontwerp van de hub.

#### Relevante hulpmiddelen

- De procesregisseur gebruikt hiervoor bij voorkeur [CIM GMES](https://energiehubs.nl/digitaal/tools/cim-gmes).

**Positie** · Voorgaande stap: `bnt` (2.2 Lever de nettopologie en de lokale congestiesituatie aan), `aaa` (1.5 Lever een overzicht van de aanwezige assets aan) · Volgende stap: `aoe` (3.4 Analyseer het ontwerpvoorstel energetisch)

### 2.4 Lever de toekomstplannen voor het energienet aan (`anp`)

Wie: netbeheerder · Aspect: NB · Labels: C1.1.5?, B2 Kader, ADE1.2 delen · Pagina: https://energiehubs.nl/digitaal/it-landschap/analyseren-netsituatie-en-haalbaarheid/lever-toekomstplannen-energienet

De netbeheerder deelt de relevante plannen voor het net, zoals verwachte netwijzigingen en wanneer congestiepunten zijn opgelost. Zo weet de groep of de plek technisch haalbaar is en wat er de komende jaren verandert. De netbeheerder levert dit in een gestandaardiseerd ontwerpformaat, zoals CIM-GMES of ESDL. Omdat het om vertrouwelijke netplannen gaat, kan de uitwisseling via een gecontroleerde data space lopen.

##### Data-uitwisseling tussen GTO en netbeheerder

- **Welke data:** Planning met betrekking tot het oplossen van de congestie + (indien relevant) planning met betrekking tot andere werken aan het net.
- **Richting:** van NB naar GTO.
- **IT-component:** Ontwerp in gestandaardiseerd ontwerpformaat (CIM-GMES of ESDL).
- **Commitment:** verplicht ontwerpformaat.

#### Relevante hulpmiddelen

- De netbeheerder gebruikt hiervoor bij voorkeur [EnergyDataSpace](https://energiehubs.nl/digitaal/tools/energydataspace).
- De netbeheerder gebruikt hiervoor bij voorkeur [CIM GMES](https://energiehubs.nl/digitaal/tools/cim-gmes).

**Positie** · Voorgaande stap: `bnt` (2.2 Lever de nettopologie en de lokale congestiesituatie aan) · Volgende stap: `moa` (3.3 Maak ontwerpvoorstellen met assets en regelstrategie), `aoe` (3.4 Analyseer het ontwerpvoorstel energetisch)

### 2.5 Bepaal de financiële haalbaarheid (`bfh`)

Wie: procesregisseur · Aspect: FIN · Labels: A1 Ontw · Pagina: https://energiehubs.nl/digitaal/it-landschap/analyseren-netsituatie-en-haalbaarheid/bepaal-financiele-haalbaarheid

De procesregisseur rekent door of de hub financieel uit kan. Dit levert een eerste business case op, de basis waarmee je latere keuzes vergelijkt. Zo weet de groep vroeg of het plan kansrijk genoeg is om door te zetten.

#### Relevante hulpmiddelen

- De procesregisseur gebruikt hiervoor bij voorkeur [BusCaseTool](https://energiehubs.nl/digitaal/tools/buscasetool).
- De procesregisseur gebruikt hiervoor bij voorkeur [Cost DB](https://energiehubs.nl/digitaal/tools/cost-db).

**Positie** · Voorgaande stap: `vgp` (1.7 Verzamel de groeiplannen van alle deelnemers) · Volgende stap: `bhh` (2.6 Beoordeel de haalbaarheid van de energiehub), `mor` (3.6 Werk de organisatie en rolverdeling van het ontwerp uit), `aoj` (3.7 Analyseer het ontwerpvoorstel juridisch), `aoc` (3.8 Analyseer het ontwerpvoorstel economisch)

### 2.6 Beoordeel de haalbaarheid van de energiehub (`bhh`)

Wie: procesregisseur · Aspect: SW · Labels: A1 Ontw, ADE1.1.4 ontw · Pagina: https://energiehubs.nl/digitaal/it-landschap/analyseren-netsituatie-en-haalbaarheid/beoordeel-haalbaarheid-energiehub

De procesregisseur weegt de technische, energetische en financiele uitkomsten samen. Op basis daarvan bepaalt de groep of de energiehub kansrijk genoeg is om verder uit te werken. Dit is het go/no-go-moment voor de verkenning.

#### Relevante hulpmiddelen

- De procesregisseur kan hiervoor [GTO checklist](https://energiehubs.nl/digitaal/tools/gto-checklist) gebruiken.

**Positie** · Voorgaande stap: `bfh` (2.5 Bepaal de financiële haalbaarheid), `bnt` (2.2 Lever de nettopologie en de lokale congestiesituatie aan), `vgp` (1.7 Verzamel de groeiplannen van alle deelnemers) · Volgende stap: `sho` (3.1 Selecteer een ontwerper), `bha` (3.2 Kies de lokale sturingsoplossing: eigen EMS of gateway)
