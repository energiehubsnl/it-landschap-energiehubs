---
name: it-landschap-energiehubs
description: Het IT landschap voor energiehubs (versie 1.5) van het Kennisplatform Energiehubs (energiehubs.nl/digitaal) - alle digitale stappen om een energiehub op te zetten en te laten draaien - 4 fases, 11 hoofdactiviteiten, 92 activiteiten met wie ze uitvoert, voorgangers en opvolgers, data-uitwisseling tussen GTO en netbeheerder, en 42 IT tools en bouwblokken (CEMS, EMS, S2, EEBus, ModBus, ESDL, CIM GMES, HetNormo, beheer- en ingebruiknameprotocol). Gebruik deze skill altijd bij vragen over IT, data of sturing van een energiehub, ook als 'IT landschap' niet genoemd wordt - bijvoorbeeld welke gegevens een collectief of GTO met de netbeheerder uitwisselt, hoe je een CEMS of operator uitvraagt, welke standaarden je voor assetsturing gebruikt, wie meetdata levert, hoe draaiplannen, contractgrenzen en afrekening werken, wat een operator of hub-administrateur doet, of wat codes als ahp, bnt, B4 MMC of ADE1.2 betekenen. Ook voor Engelstalige vragen over IT for Dutch energy hubs.
---

# IT landschap voor energiehubs

Een energiehub opzetten is samenwerken, en daarvoor moeten gegevens kloppen en op elkaar aansluiten. Het IT landschap van het Kennisplatform Energiehubs zet alle digitale stappen op een rij: per activiteit wie hem uitvoert, wat eraan voorafgaat en wat erna komt, welke gegevens je met de netbeheerder uitwisselt en welke IT tools je erbij gebruikt. Deze skill bevat de volledige inhoud zoals die op https://energiehubs.nl/digitaal/it-landschap staat (versie 1.5, stand 8 december 2026), aangevuld met de rollen en begrippen uit de downloadversie.

Het IT landschap is opgesteld door Netbeheer Nederland vanuit het Landelijk Actieprogramma Netcongestie, samen met de netbeheerders, DNV, Simbon en marktpartijen. Het is de digitale kant van het algemene Stappenplan Energiehubs (https://energiehubs.nl/stappenplan), dat de hele aanpak zonder IT-details beschrijft.

## Opbouw

| Fase | Hoofdactiviteiten |
| --- | --- |
| Verkennen | 1 Verken deelnemers en profielen · 2 Analyseer netsituatie en haalbaarheid |
| Ontwerpen | 3 Maak ontwerp en stel vast · 4 Doe uitvragen voor CEMS en operator · 5 Pas het ontwerp aan |
| Realiseren | 6 Contracteer partijen · 7 Implementeer ontwerp · 8 Oplevering en inbedrijfname |
| Exploiteren | 9 Bestuur en bewaak het systeem · 10 Beheer gebruik en financiën · 11 Doorontwikkeling van de hub |

Elke **activiteit** heeft:
- een nummer (bijvoorbeeld 2.2) en een **code** van drie letters (bijvoorbeeld `bnt`). Voorgangers en opvolgers verwijzen naar die codes, en samen vormen ze een keten van activiteit naar activiteit;
- **wie** de activiteit uitvoert (een rol zoals deelnemer, procesregisseur, netbeheerder, operator of CEMS-leverancier) en het **aspect** (SW software, HW hardware, PP processen, NB netbeheerder, FIN financieel, ARCH architectuur, WR wet- en regelgeving);
- **labels**: de NBNL-activeringsrol (B1–B4, A1–A5), het onderdeel van de Actie-Agenda Digitalisering Energiesysteem (ADE…) en soms NB-ility-capabilities (C.x.x.x);
- een uitleg, eventueel een groen blok **data-uitwisseling tussen GTO en netbeheerder** (welke data, richting, IT-component, commitment), en **relevante hulpmiddelen**: welke IT tool je gebruikt en of dat verplicht, aanbevolen (bij voorkeur) of mogelijk is.

## Waar staat wat

Lees alleen wat je nodig hebt.

| Bestand | Inhoud | Lees bij |
| --- | --- | --- |
| `references/overzicht.md` | Doel en aantal activiteiten per hoofdactiviteit, link naar de download | Elke vraag over het geheel |
| `references/activiteiten-index.md` | Alle 92 activiteiten: code, nummer, titel, wie, voorgaand en volgend | Een activiteit of code opzoeken, een keten volgen, alle taken van één rol |
| `references/activiteit-<nn>-<naam>.md` | Alles van één hoofdactiviteit: intro, tabel met activiteiten, daarna per activiteit de volledige uitleg | Vragen over een fase of activiteit |
| `references/data-uitwisseling-gto-nb.md` | De 11 activiteiten waarin GTO en netbeheerder gegevens uitwisselen | Vragen over data tussen collectief en netbeheerder |
| `references/it-tools.md` | De 42 IT tools en bouwblokken: type, code, status, uitleg, bron en bij welke activiteiten ze horen | Vragen over een standaard, protocol of hulpmiddel |
| `references/rollen.md` | De 19 rollen (actoren en systemen) met toelichting | Wie doet wat, wat is een operator, GUE, CEMS |
| `references/begrippen.md` | Aspecten, typeringen, NBNL-activeringsrollen, ADE-onderdelen | De labels bij een activiteit uitleggen |
| `references/updates.md` | Wijzigingen per versie van het IT landschap | Vragen over de versie |

Elke activiteit begint in het bestand met `### <nr> <titel> (`<code>`)`, bijvoorbeeld `### 2.2 Lever de nettopologie en de lokale congestiesituatie aan (`bnt`)`. Een begrip dat in meerdere activiteiten terugkomt (bijvoorbeeld draaiplan, deellimiet, HetNormo), zoek je in alle bestanden in `references/` tegelijk.

## Zo gebruik je de skill

**Wat moet er in deze fase digitaal gebeuren?** Geef de activiteiten van de hoofdactiviteit(en) in volgorde, met wie ze uitvoert, en noem waar data met de netbeheerder wordt uitgewisseld.

**Wat moet ik als <rol> doen?** Filter `activiteiten-index.md` op de kolom *Wie* en geef per fase de activiteiten van die rol, met de IT tools die erbij horen.

**Welke gegevens wisselen we uit met de netbeheerder?** Gebruik `data-uitwisseling-gto-nb.md`: per activiteit welke data, van wie naar wie, in welk formaat en hoe bindend.

**Welke standaard of tool gebruik je waarvoor?** Zoek de tool in `it-tools.md` en noem de status (bestaand, nog in ontwikkeling, nog te ontwikkelen of verouderd) en bij welke activiteiten hij verplicht, aanbevolen of mogelijk is.

**Wat komt hierna / wat moet eerst?** Volg de codes bij *Positie* (voorgaande en volgende stap). Een activiteit kan meerdere voorgangers of opvolgers hebben.

**Wat betekent dit label of deze code?** Codes van drie letters zijn activiteiten (zie de index) of IT tools (zie `it-tools.md`, veld Code); labels als B4 MMC, A2 CEMS NB en ADE1.2 delen staan in `begrippen.md`.

## Zo schrijf je antwoorden

- Antwoord in de taal van de vraag; de inhoud is Nederlands, vertaal die zo nodig.
- Blijf bij de inhoud van het IT landschap. Vul geen eisen, formaten, termijnen of productnamen aan die er niet staan. Veel bouwblokken zijn nog in ontwikkeling en protocollen verschillen per netbeheerder; zeg dat erbij en raad aan de actuele stand bij de netbeheerder of leverancier te checken.
- Noem een activiteit met nummer, titel en code, bijvoorbeeld *2.2 Lever de nettopologie en de lokale congestiesituatie aan (`bnt`)*, en link naar de pagina zodat de lezer verder kan.
- Maak het concreet: wie levert wat aan wie, in welk formaat, met welk hulpmiddel.
- Gaat de vraag over de hele aanpak van een energiehub (groep vormen, businessplan, contracten, rechtsvorm) en niet over IT, verwijs dan naar het algemene Stappenplan Energiehubs: https://energiehubs.nl/stappenplan.
- Een paar afkortingen staan niet uitgeschreven in begrippen.md. Gebruik dan de gangbare betekenis: GTO = groepstransportovereenkomst, GTV = gecontracteerd transportvermogen, CSP = congestion service provider, BSP = balancing service provider, CEMS = collectief energiemanagementsysteem, EMS = energiemanagementsysteem (per deelnemer).
- De rollen *operator* en *technische hub beheerder* kunnen bij dezelfde partij liggen, maar dat hoeft niet. Noem bij vragen over taken in de exploitatie beide rollen apart, met hun eigen activiteiten.
- Zoek een begrip in alle bestanden van references/ tegelijk (bijvoorbeeld met grep), zodat je ook de vermeldingen in activiteiten en tools vindt.
- Deze skill is een momentopname. Bij twijfel over de actualiteit is https://energiehubs.nl/digitaal/it-landschap leidend (wijzigingen: https://energiehubs.nl/digitaal/it-landschap/updates).

## Bron en versie

Skillversie 1.5.0 (1.5 = versie van het IT landschap op energiehubs.nl, laatste cijfer = verbeteringen aan de skill).

IT landschap voor energiehubs, versie 1.5 (november 2026), Kennisplatform Energiehubs - https://energiehubs.nl/digitaal/it-landschap. Rollen, begrippen, *wie* en *aspect* komen uit de downloadversie v1.5 (link in `references/overzicht.md`). Licentie: CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/): gebruik en aanpassen mag met bronvermelding, aangepaste versies deel je onder dezelfde licentie. Broncode en updates: https://github.com/energiehubsnl/it-landschap-energiehubs.
