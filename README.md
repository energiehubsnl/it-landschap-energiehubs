<img src="assets/beeldmerk.svg" alt="" width="64" height="64">

# IT landschap voor energiehubs als Claude-skill

**Versie 1.5.0** · inhoud: IT landschap voor energiehubs versie 1.5 (energiehubs.nl, november 2026) · [wijzigingen](CHANGELOG.md)

*English summary: see [English](#english) below.*

## In het kort

**Wat is een skill?** Een soort spiekbriefje voor een AI-assistent zoals Claude. Hierin staat het IT landschap voor energiehubs. De assistent weet dan precies wat erin staat en hoeft niet te gokken.

**Hoe werk je ermee?** Download het bestand `it-landschap-energiehubs.skill` bij [Releases](../../releases/latest) en zet het in Claude, bij Instellingen › Skills. Daarna stel je gewoon je vraag, bijvoorbeeld *"Welke gegevens moeten wij met de netbeheerder delen?"* Claude pakt het spiekbriefje er zelf bij.

**Wat heb je eraan?** Antwoorden die kloppen met wat op energiehubs.nl staat, met de juiste activiteit, IT tool en link erbij. Je hoeft niet zelf alles door te lezen. En de skill is openbaar: iedereen mag hem gebruiken.

**Werkt het ook in ChatGPT?** Ja, als je een zakelijk abonnement hebt (Business, Enterprise of Edu): ChatGPT gebruikt hetzelfde soort skills. Zie [Installeren](#installeren).

Het [IT landschap voor energiehubs](https://energiehubs.nl/digitaal/it-landschap) van het Kennisplatform Energiehubs, als skill voor [Claude](https://claude.ai). Het IT landschap zet alle digitale stappen op een rij die nodig zijn om een energiehub op te zetten en te laten draaien. Met deze skill kent Claude ze allemaal: wie wat doet, wat eraan voorafgaat, welke gegevens je met de netbeheerder uitwisselt en welke IT tools je gebruikt. Je kunt dan bijvoorbeeld vragen:

- *"Welke gegevens wisselen wij als GTO uit met de netbeheerder, en in welk formaat?"*
- *"Wat moet de operator doen zodra de hub draait?"*
- *"Hoe pak je de uitvraag voor een CEMS aan, en welke hulpmiddelen zijn er?"*
- *"Wat is het verschil tussen S2, EEBus en ModBus, en wanneer gebruik je welke?"*
- *"Wat betekent `bnt`, en wat komt daarna?"*

Claude antwoordt op basis van de inhoud van het IT landschap en verwijst naar de pagina's op energiehubs.nl, zodat je verder kunt lezen.

## Wat zit erin

Versie 1.5 van het IT landschap, zoals het op 8 december 2026 op energiehubs.nl stond:

| Fase | Hoofdactiviteiten |
| --- | --- |
| Verkennen | 1 Verken deelnemers en profielen · 2 Analyseer netsituatie en haalbaarheid |
| Ontwerpen | 3 Maak ontwerp en stel vast · 4 Doe uitvragen voor CEMS en operator · 5 Pas het ontwerp aan |
| Realiseren | 6 Contracteer partijen · 7 Implementeer ontwerp · 8 Oplevering en inbedrijfname |
| Exploiteren | 9 Bestuur en bewaak het systeem · 10 Beheer gebruik en financiën · 11 Doorontwikkeling van de hub |

- **92 activiteiten**, elk met een code, wie hem uitvoert, voorgaande en volgende stappen, uitleg en labels
- bij **11 activiteiten** de data-uitwisseling tussen GTO en netbeheerder: welke data, welke richting, welk formaat en hoe bindend
- bij **66 activiteiten** de relevante hulpmiddelen, met of de tool verplicht, aanbevolen of mogelijk is
- **42 IT tools en bouwblokken**: standaarden, protocollen, hulpmiddelen en processen, met status en bron
- de **rollen** (zoals deelnemer, procesregisseur, operator, CEMS-leverancier, meetbedrijf) en de **begrippen** achter de labels (NBNL-activeringsrollen, Actie-Agenda Digitalisering Energiesysteem), uit de downloadversie

## Installeren

Download `it-landschap-energiehubs.skill` bij de nieuwste [release](../../releases/latest).

**Claude (web en desktop-app).** Ga naar Instellingen, onderdeel Skills, en upload het bestand. Zie je die optie niet, dan staan skills voor jouw account nog uit; in een organisatie regelt de beheerder dat.

**ChatGPT.** Skills werken ook in ChatGPT, voorlopig alleen bij Business, Enterprise, Healthcare en Edu. Kies in ChatGPT bij Skills voor toevoegen en upload vanaf je computer (zie de [uitleg van OpenAI](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)). Een `.skill`-bestand is een zip; hernoem het zo nodig naar `it-landschap-energiehubs.zip`. Wij hebben de skill vooral in Claude getest.

**Claude Code.** Zet de map `it-landschap-energiehubs/` in je skills-map:

```bash
git clone https://github.com/energiehubsnl/it-landschap-energiehubs.git
```

```bash
cp -r it-landschap-energiehubs/it-landschap-energiehubs ~/.claude/skills/
```

Daarna pakt Claude de skill vanzelf op zodra je een vraag stelt over IT, data of sturing van een energiehub.

## Opbouw van deze repository

```
it-landschap-energiehubs/        de skill
├── SKILL.md                     instructies voor Claude
└── references/                  de inhoud van het IT landschap
    ├── overzicht.md             alle hoofdactiviteiten op een rij
    ├── activiteiten-index.md    alle 92 activiteiten met code, wie, voorgaand en volgend
    ├── activiteit-01-… t/m activiteit-11-…
    ├── data-uitwisseling-gto-nb.md
    ├── it-tools.md              de 42 IT tools en bouwblokken
    ├── rollen.md
    ├── begrippen.md
    └── updates.md
scripts/                         de inhoud opnieuw ophalen van energiehubs.nl
```

## Bijwerken

De inhoud komt rechtstreeks van energiehubs.nl; rollen, begrippen en de kolommen *wie* en *aspect* komen uit de Excel in de download op dezelfde pagina. Na een wijziging haal je alles opnieuw op met Google Chrome en Python 3:

```bash
pip install -r scripts/requirements.txt
```

```bash
python scripts/fetch_live.py /tmp/it-landschap-crawl && python scripts/build_skill.py /tmp/it-landschap-crawl "<pad naar de Excel uit de download>"
```

`SKILL.md` wordt met de hand bijgehouden. Wijzigingen staan in [CHANGELOG.md](CHANGELOG.md).

## Versies

Het versienummer heeft de vorm **1.5.x**:

- **1.5** is de versie van het IT landschap op energiehubs.nl waarop de skill is gebaseerd.
- **x** telt de verbeteringen aan de skill zelf: betere instructies, aanvullingen of lessen uit het gebruik.

Verschijnt er een nieuwe versie van het IT landschap op de website, dan volgt de skill: bij IT landschap 1.6 wordt het 1.6.0. Elke versie staat als [release](../../releases) met het bijbehorende `.skill`-bestand.

## Let op

Deze skill is een momentopname. Veel IT-bouwblokken zijn nog in ontwikkeling en afspraken verschillen per netbeheerder; [energiehubs.nl/digitaal/it-landschap](https://energiehubs.nl/digitaal/it-landschap) is altijd leidend. Claude kan fouten maken: controleer belangrijke beslissingen bij je netbeheerder, leverancier of adviseur.

Zie je iets wat niet klopt? Laat het weten via de feedbackknop op [energiehubs.nl/digitaal/it-landschap](https://energiehubs.nl/digitaal/it-landschap) of via [info@energiehubs.nl](mailto:info@energiehubs.nl).

## Licentie

[![CC BY-SA 4.0](https://img.shields.io/badge/licentie-CC%20BY--SA%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-sa/4.0/deed.nl)

Deze repository valt onder [Creative Commons Naamsvermelding-GelijkDelen 4.0 Internationaal (CC BY-SA 4.0)](https://creativecommons.org/licenses/by-sa/4.0/deed.nl). Je mag de skill en de inhoud vrij gebruiken, delen en aanpassen, ook commercieel, als je:

- **de bron vermeldt**: IT landschap voor energiehubs, Kennisplatform Energiehubs, met een link naar https://energiehubs.nl/digitaal/it-landschap en naar de licentie, en aangeeft wat je hebt veranderd;
- **gelijk deelt**: deel je een aangepaste versie, dan doe je dat onder dezelfde licentie. Zo blijft het IT landschap altijd openbaar.

Naam en logo van het Kennisplatform Energiehubs vallen niet onder de licentie. De volledige tekst staat in [LICENSE](LICENSE).

## Over het IT landschap en het Kennisplatform Energiehubs

Het IT landschap is opgesteld door Netbeheer Nederland vanuit het Landelijk Actieprogramma Netcongestie, samen met de netbeheerders, DNV, Simbon en marktpartijen, en staat op het [Kennisplatform Energiehubs](https://energiehubs.nl). Het is de digitale kant van het [Stappenplan Energiehubs](https://energiehubs.nl/stappenplan), dat de hele aanpak zonder IT-details beschrijft.

Het Kennisplatform Energiehubs helpt ondernemers, overheden en adviseurs op weg met praktische kennis, tools en voorbeelden over energiehubs. Een initiatief van het Ministerie van Economische Zaken en Klimaat, Rijksdienst voor Ondernemend Nederland (RVO), Netbeheer Nederland en het Programma Verduurzaming Bedrijventerreinen (PVB).

---

## English

This repository contains the [IT landschap voor energiehubs](https://energiehubs.nl/digitaal/it-landschap) (IT landscape for energy hubs) of the Dutch Kennisplatform Energiehubs, packaged as a skill for [Claude](https://claude.ai). The IT landscape lists every digital step needed to set up and run an energy hub. With the skill installed, Claude knows who does what, what comes before and after, which data a group exchanges with the grid operator and which IT tools to use. It answers in the language of your question and links to the relevant pages on energiehubs.nl. The content itself is in Dutch.

An energy hub is a group of businesses, often on a business park, that share grid capacity and coordinate how they generate, store and use electricity. In the Netherlands this is one of the main answers to grid congestion.

**Version.** 1.5.0. The version number follows the IT landscape: 1.5 is the version on energiehubs.nl that the skill is based on, and the last number counts improvements to the skill itself. A new version on the website (for example 1.6) restarts the count (1.6.0).

**What's included.** Version 1.5 of the IT landscape, as published on energiehubs.nl on December 8, 2026:

- 4 phases (Exploration, Design, Realization, Operation) and 11 main activities
- 92 activities, each with a three-letter code, who carries it out, predecessors and successors, an explanation and labels
- for 11 activities, the data exchange between the group transmission agreement (GTO) and the grid operator: which data, which direction, which format and how binding
- 42 IT tools and building blocks (standards, protocols, tools and processes such as CEMS, S2, EEBus, ModBus, ESDL and CIM GMES), with their status and sources
- the roles and the glossary behind the labels, taken from the downloadable version

**Example questions.** "Which data do we exchange with the grid operator as a GTO, and in which format?" · "What does the operator do once the hub is running?" · "What is the difference between S2, EEBus and ModBus?"

**Installation.** Download `it-landschap-energiehubs.skill` from the latest [release](../../releases/latest). In Claude (web or desktop app), upload it under Settings → Skills. In Claude Code, copy the folder `it-landschap-energiehubs/` to `~/.claude/skills/`. ChatGPT supports the same skill format on Business, Enterprise, Healthcare and Edu plans: upload it under Skills (rename the file to `.zip` if needed). We have mainly tested the skill in Claude.

**Please note.** The skill is a snapshot. Many IT building blocks are still being developed and arrangements differ per grid operator, so [energiehubs.nl/digitaal/it-landschap](https://energiehubs.nl/digitaal/it-landschap) is always leading. Claude can make mistakes: check important decisions with your grid operator, supplier or advisor. Feedback is welcome at [info@energiehubs.nl](mailto:info@energiehubs.nl).

**License.** This repository is licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). You may use, share and adapt it, also commercially, as long as you credit "IT landschap voor energiehubs, Kennisplatform Energiehubs" with a link to energiehubs.nl/digitaal/it-landschap, and share adapted versions under the same license. The name and logo of the Kennisplatform Energiehubs are not covered by the license.

**About.** The IT landscape was drawn up by Netbeheer Nederland as part of the national grid congestion action program (Landelijk Actieprogramma Netcongestie), together with the grid operators, DNV, Simbon and market parties. It is the digital side of the [Stappenplan Energiehubs](https://energiehubs.nl/stappenplan), the general roadmap for energy hubs. The Kennisplatform Energiehubs is an initiative of the Dutch Ministry of Economic Affairs and Climate Policy, the Netherlands Enterprise Agency (RVO), Netbeheer Nederland and the Programma Verduurzaming Bedrijventerreinen (PVB). [About us (EN)](https://energiehubs.nl/en-en/knowledge-platform-energyhubs)
