# Hoofdactiviteit 1 · Verken deelnemers en profielen

Fase: Verkennen · Pagina: https://energiehubs.nl/digitaal/it-landschap/verkennen-deelnemers-en-profielen

**Doel:** Breng in kaart wie meedoet en verzamel de energieprofielen en groeiplannen van de deelnemers.

In deze stap verkent de groep wie er kan meedoen aan de energiehub. De initiatiefnemers wijzen een procesregisseur aan, en de deelnemers leveren hun huidige energieprofiel, hun groeiplannen en een overzicht van hun assets aan. Samen vormt dat de basis voor de analyse en het ontwerp.

## Activiteiten

| Nr | Code | Activiteit | Wie |
| --- | --- | --- | --- |
| 1.1 | `apr` | Kies een procesregisseur en verdeel de rollen | deelnemer |
| 1.2 | `bmd` | Bepaal de mogelijke deelnemers van de energiehub | procesregisseur |
| 1.3 | `ahp` | Lever het huidige energieprofiel aan | deelnemer |
| 1.4 | `agp` | Lever het groeiplan voor opwek en verbruik aan | deelnemer |
| 1.5 | `aaa` | Lever een overzicht van de aanwezige assets aan | deelnemer |
| 1.6 | `bhp` | Bundel de huidige profielen | procesregisseur |
| 1.7 | `vgp` | Verzamel de groeiplannen van alle deelnemers | procesregisseur |

### 1.1 Kies een procesregisseur en verdeel de rollen (`apr`)

Wie: deelnemer · Aspect: SW · Labels: B4 MMC, ADE1.2 delen · Pagina: https://energiehubs.nl/digitaal/it-landschap/verkennen-deelnemers-en-profielen/kies-procesregisseur-verdeel-rollen

Aan het begin wijzen de initiatiefnemers samen een procesregisseur aan. Die persoon trekt de verkenning en bewaakt het proces. Ook leg je nu vast wie welke rol oppakt, zodat voor iedereen duidelijk is wie wat doet.

**Positie** · Voorgaande stap: `geen` · Volgende stap: `bmd` (1.2 Bepaal de mogelijke deelnemers van de energiehub)

### 1.2 Bepaal de mogelijke deelnemers van de energiehub (`bmd`)

Wie: procesregisseur · Labels: A1 Ontw · Pagina: https://energiehubs.nl/digitaal/it-landschap/verkennen-deelnemers-en-profielen/bepaal-mogelijke-deelnemers-energiehub

De procesregisseur onderzoekt welke partijen op het bedrijventerrein samen een energiehub zouden kunnen vormen. Denk aan buren op hetzelfde deel van het net. Dit levert een eerste groslijst van mogelijke deelnemers op.

#### Relevante hulpmiddelen

- De procesregisseur kan hiervoor [Data Products NBNL](https://energiehubs.nl/digitaal/tools/data-products-nbnl) gebruiken.

**Positie** · Voorgaande stap: `apr` (1.1 Kies een procesregisseur en verdeel de rollen) · Volgende stap: `ahp` (1.3 Lever het huidige energieprofiel aan), `agp` (1.4 Lever het groeiplan voor opwek en verbruik aan), `aaa` (1.5 Lever een overzicht van de aanwezige assets aan)

### 1.3 Lever het huidige energieprofiel aan (`ahp`)

Wie: deelnemer · Aspect: SW · Labels: B4 MMC, ADE1.2 delen · Pagina: https://energiehubs.nl/digitaal/it-landschap/verkennen-deelnemers-en-profielen/lever-huidige-energieprofiel

De deelnemer deelt het huidige verbruik en de opwek met de procesregisseur. Dat kan met een export uit een portal zoals HetNormo, via het meetbedrijf, of met een API-koppeling naar het EMS. Dit profiel vormt samen met de gegevens van de anderen de basis voor het ontwerp van de hub.

#### Relevante hulpmiddelen

- De deelnemer kan hiervoor [Data Products NBNL](https://energiehubs.nl/digitaal/tools/data-products-nbnl) gebruiken.
- De deelnemer kan hiervoor [energieprofiel formaat](https://energiehubs.nl/digitaal/tools/energieprofiel-formaat) gebruiken.

**Positie** · Voorgaande stap: `bmd` (1.2 Bepaal de mogelijke deelnemers van de energiehub) · Volgende stap: `bhp` (1.6 Bundel de huidige profielen)

### 1.4 Lever het groeiplan voor opwek en verbruik aan (`agp`)

Wie: deelnemer · Aspect: SW · Labels: B1 Data, ADE1.2 delen · Pagina: https://energiehubs.nl/digitaal/it-landschap/verkennen-deelnemers-en-profielen/lever-groeiplan-opwek-verbruik

De deelnemer geeft aan hoe het energiegebruik en de opwek zich naar verwachting ontwikkelen. Dit groeiplan mag in tekstvorm, met offertes als onderbouwing. Zo houdt het ontwerp rekening met de toekomst en niet alleen met de situatie van nu.

#### Relevante hulpmiddelen

- Hiervoor is nog geen IT bouwblok beschikbaar/gekozen.

**Positie** · Voorgaande stap: `bmd` (1.2 Bepaal de mogelijke deelnemers van de energiehub) · Volgende stap: `vgp` (1.7 Verzamel de groeiplannen van alle deelnemers)

### 1.5 Lever een overzicht van de aanwezige assets aan (`aaa`)

Wie: deelnemer · Aspect: HW · Labels: A3 CEMS HUB, ADE1.2 delen · Pagina: https://energiehubs.nl/digitaal/it-landschap/verkennen-deelnemers-en-profielen/lever-overzicht-aanwezige-assets

De deelnemer brengt in kaart welke installaties er achter de meter staan, zoals opwek, opslag en het eigen net. Dit gebeurt in de vorm van een schouw, bij voorkeur in een ontwerpformaat als ESDL of CIM. Met dit overzicht weet de ontwerper straks wat er al aanwezig is.

#### Relevante hulpmiddelen

- De deelnemer gebruikt hiervoor bij voorkeur [CIM GMES](https://energiehubs.nl/digitaal/tools/cim-gmes).
- De deelnemer kan hiervoor [ESDL](https://energiehubs.nl/digitaal/tools/esdl) gebruiken.

**Positie** · Voorgaande stap: `bmd` (1.2 Bepaal de mogelijke deelnemers van de energiehub) · Volgende stap: `vgp` (1.7 Verzamel de groeiplannen van alle deelnemers), `vnt` (2.3 Verzamel de netgegevens van achter en tussen de meters)

### 1.6 Bundel de huidige profielen (`bhp`)

Wie: procesregisseur · Aspect: SW · Labels: B1 Data, ADE1.2 delen · Pagina: https://energiehubs.nl/digitaal/it-landschap/verkennen-deelnemers-en-profielen/bundel-huidige-profielen

De procesregisseur voegt de aangeleverde profielen samen tot een gezamenlijk beeld van de groep. Gebruik hiervoor een simulatietool, bijvoorbeeld een tool uit de Gids op het Kennisplatform. Zo ontstaat inzicht in het gecombineerde verbruik en de opwek van de hub.

#### Relevante hulpmiddelen

- De procesregisseur moet hiervoor [energieprofiel formaat](https://energiehubs.nl/digitaal/tools/energieprofiel-formaat) gebruiken.

**Positie** · Voorgaande stap: `ahp` (1.3 Lever het huidige energieprofiel aan) · Volgende stap: `geen`

### 1.7 Verzamel de groeiplannen van alle deelnemers (`vgp`)

Wie: procesregisseur · Aspect: SW · Labels: B1 Data, ADE1.2 delen · Pagina: https://energiehubs.nl/digitaal/it-landschap/verkennen-deelnemers-en-profielen/verzamel-groeiplannen-alle-deelnemers

De procesregisseur brengt de groeiplannen van de deelnemers samen. Zo ontstaat een beeld van hoe de vraag en de opwek van de groep zich in de toekomst ontwikkelen. Dit is nodig om de hub op de juiste maat te ontwerpen.

#### Relevante hulpmiddelen

- De procesregisseur kan hiervoor [EnergyDataSpace](https://energiehubs.nl/digitaal/tools/energydataspace) gebruiken.

**Positie** · Voorgaande stap: `agp` (1.4 Lever het groeiplan voor opwek en verbruik aan), `aaa` (1.5 Lever een overzicht van de aanwezige assets aan) · Volgende stap: `adh` (2.1 Lever de lijst met beoogde deelnemers aan), `bfh` (2.5 Bepaal de financiële haalbaarheid), `bhh` (2.6 Beoordeel de haalbaarheid van de energiehub)
