# Hoofdactiviteit 5 · Pas het ontwerp aan

Fase: Ontwerpen · Pagina: https://energiehubs.nl/digitaal/it-landschap/aanpassen-ontwerp

**Doel:** Analyseer wijzigingsvoorstellen, laat uitbreidingen toetsen door de netbeheerder en beslis over aanpassingen van het ontwerp.

Deze stap volgt als een draaiende energiehub moet veranderen. Analyseer wijzigingsvoorstellen: kleine wijzigingen voert de operator zelf door, grote gaan langs de ontwerper en de netbeheerder. Het collectief beslist over de voorstellen.

## Activiteiten

| Nr | Code | Activiteit | Wie |
| --- | --- | --- | --- |
| 5.1 | `awv` | Analyseer voorstellen en voer kleine wijzigingen door | operator |
| 5.2 | `agw` | Analyseer de grote wijzigingsvoorstellen | ontwerper |
| 5.3 | `cgu` | Deel de goedgekeurde uitbreidingsplannen met de netbeheerder | ontwerper |
| 5.4 | `twv` | Toets de uitbreidingsplannen en koppel het resultaat terug | netbeheerder |
| 5.5 | `bwv` | Beslis over de wijzigingsvoorstellen | collectief |

### 5.1 Analyseer voorstellen en voer kleine wijzigingen door (`awv`)

Wie: operator · Aspect: SW · Labels: A1 Ontw · Pagina: https://energiehubs.nl/digitaal/it-landschap/aanpassen-ontwerp/analyseer-voorstellen-voer-kleine-wijzigingen

De operator beoordeelt de binnengekomen wijzigingsvoorstellen. Kleine wijzigingen voert de operator zelf door. Hierbij helpen hulpmiddelen zoals de ontwerptool, een digital twin, de business case en het verrekenmodel.

**Positie** · Voorgaande stap: `bdo` (3.14 Stel het definitieve ontwerp vast) · Volgende stap: `twv` (5.4 Toets de uitbreidingsplannen en koppel het resultaat terug)

### 5.2 Analyseer de grote wijzigingsvoorstellen (`agw`)

Wie: ontwerper · Labels: A1 Ontw · Pagina: https://energiehubs.nl/digitaal/it-landschap/aanpassen-ontwerp/analyseer-grote-wijzigingsvoorstellen

Grote wijzigingen gaan naar de ontwerper voor een grondige analyse. Die kijkt wat de wijziging betekent voor het ontwerp en de hub. Zo wordt een ingrijpende wijziging zorgvuldig voorbereid.

**Positie** · Voorgaande stap: `bdo` (3.14 Stel het definitieve ontwerp vast) · Volgende stap: `geen`

### 5.3 Deel de goedgekeurde uitbreidingsplannen met de netbeheerder (`cgu`)

Wie: ontwerper · Aspect: PP · Labels: A4 OPEN · Pagina: https://energiehubs.nl/digitaal/it-landschap/aanpassen-ontwerp/deel-goedgekeurde-uitbreidingsplannen-netbeheerder

De ontwerper legt de goedgekeurde uitbreidingsplannen voor aan de netbeheerder. Dit kan gaan om een groter groepstransportvermogen (GTV), de capaciteit die de groep samen mag gebruiken, of om nieuwe deelnemers. In de aanvraag staan onder meer het verwachte toekomstige verbruik, de nieuwe deelnemers en de nieuwe regelbare assets. Gebruik het template voor de uitbreidingsaanvraag, met het ontwerp voor en na en de wijzigingen duidelijk gemarkeerd.

##### Data-uitwisseling tussen GTO en netbeheerder

- **Welke data:** Aanvraag voor aanpassing van het GTV + Toekomstig verwacht energieverbruik en/of profiel + Nieuwe deelnemers + Nieuwe regelbare assets en andere ontwerpzaken.
- **Richting:** van GTO naar NB.
- **IT-component:** Template voor uitbreidingsaanvraag, ontwerp voor en na met delta markering.
- **Commitment:** verplicht.

**Positie** · Voorgaande stap: `geen` · Volgende stap: `geen`

### 5.4 Toets de uitbreidingsplannen en koppel het resultaat terug (`twv`)

Wie: netbeheerder · Aspect: NB · Labels: C.3.1.1, A1 Ontw · Pagina: https://energiehubs.nl/digitaal/it-landschap/aanpassen-ontwerp/toets-uitbreidingsplannen-koppel-resultaat-terug

De netbeheerder toetst de uitbreidingsplannen van de groep. Het toetsresultaat, met eventueel aangepaste (deel)limieten en een aangepast contract, gaat terug naar het collectief. Dit loopt via het standaardproces voor wijzigingen bij de regionale netbeheerder (ESMD/PGMD). Het aangepaste ontwerp wordt met revisiemarkering vastgelegd.

##### Data-uitwisseling tussen GTO en netbeheerder

- **Welke data:** Aangepaste (deel) limieten, aangepast contract.
- **Richting:** van NB naar GTO.
- **IT-component:** Ontwerp in gestandaardiseerd ontwerpformaat (CIM-GMES of ESDL) met revisiemarkering.
- **Commitment:** GTO.

**Positie** · Voorgaande stap: `awv` (5.1 Analyseer voorstellen en voer kleine wijzigingen door) · Volgende stap: `bwv` (5.5 Beslis over de wijzigingsvoorstellen)

### 5.5 Beslis over de wijzigingsvoorstellen (`bwv`)

Wie: collectief · Aspect: ARCH · Labels: A1 Ontw · Pagina: https://energiehubs.nl/digitaal/it-landschap/aanpassen-ontwerp/beslis-over-wijzigingsvoorstellen

Het collectief neemt het besluit over de voorgestelde wijzigingen. Zo bepaalt de groep zelf wat er verandert. Na akkoord kunnen de wijzigingen worden uitgevoerd.

**Positie** · Voorgaande stap: `twv` (5.4 Toets de uitbreidingsplannen en koppel het resultaat terug) · Volgende stap: `isw` (7.9 Voer de benodigde softwarewijzigingen door), `ihw` (7.10 Voer de benodigde hardwarewijzigingen door)
