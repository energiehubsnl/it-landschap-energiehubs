# Index van alle activiteiten

Elke activiteit heeft een code van drie letters. Voorgangers en opvolgers verwijzen naar die codes.

| Code | Nr | Activiteit | Hoofdactiviteit | Wie | Voorgaand | Volgend |
| --- | --- | --- | --- | --- | --- | --- |
| `apr` | 1.1 | Kies een procesregisseur en verdeel de rollen | Verken deelnemers en profielen | deelnemer | geen | bmd |
| `bmd` | 1.2 | Bepaal de mogelijke deelnemers van de energiehub | Verken deelnemers en profielen | procesregisseur | apr | ahp, agp, aaa |
| `ahp` | 1.3 | Lever het huidige energieprofiel aan | Verken deelnemers en profielen | deelnemer | bmd | bhp |
| `agp` | 1.4 | Lever het groeiplan voor opwek en verbruik aan | Verken deelnemers en profielen | deelnemer | bmd | vgp |
| `aaa` | 1.5 | Lever een overzicht van de aanwezige assets aan | Verken deelnemers en profielen | deelnemer | bmd | vgp, vnt |
| `bhp` | 1.6 | Bundel de huidige profielen | Verken deelnemers en profielen | procesregisseur | ahp | geen |
| `vgp` | 1.7 | Verzamel de groeiplannen van alle deelnemers | Verken deelnemers en profielen | procesregisseur | agp, aaa | adh, bfh, bhh |
| `adh` | 2.1 | Lever de lijst met beoogde deelnemers aan | Analyseer netsituatie en haalbaarheid | netbeheerder | vgp | bnt |
| `bnt` | 2.2 | Lever de nettopologie en de lokale congestiesituatie aan | Analyseer netsituatie en haalbaarheid | netbeheerder | adh | vnt, anp, bhh |
| `vnt` | 2.3 | Verzamel de netgegevens van achter en tussen de meters | Analyseer netsituatie en haalbaarheid | procesregisseur | bnt, aaa | aoe |
| `anp` | 2.4 | Lever de toekomstplannen voor het energienet aan | Analyseer netsituatie en haalbaarheid | netbeheerder | bnt | moa, aoe |
| `bfh` | 2.5 | Bepaal de financiële haalbaarheid | Analyseer netsituatie en haalbaarheid | procesregisseur | vgp | bhh, mor, aoj, aoc |
| `bhh` | 2.6 | Beoordeel de haalbaarheid van de energiehub | Analyseer netsituatie en haalbaarheid | procesregisseur | bfh, bnt, vgp | sho, bha |
| `sho` | 3.1 | Selecteer een ontwerper | Maak ontwerp en stel vast | collectief | bhh | moa, aoe, aot, mor, aoj, aoc |
| `bha` | 3.2 | Kies de lokale sturingsoplossing: eigen EMS of gateway | Maak ontwerp en stel vast | deelnemer | bhh | geen |
| `moa` | 3.3 | Maak ontwerpvoorstellen met assets en regelstrategie | Maak ontwerp en stel vast | ontwerper | sho, anp | sgo |
| `aoe` | 3.4 | Analyseer het ontwerpvoorstel energetisch | Maak ontwerp en stel vast | ontwerper | sho, anp, vnt | aov |
| `aot` | 3.5 | Analyseer het ontwerpvoorstel technisch | Maak ontwerp en stel vast | ontwerper | sho | aov |
| `mor` | 3.6 | Werk de organisatie en rolverdeling van het ontwerp uit | Maak ontwerp en stel vast | ontwerper | sho, bfh | vrv |
| `aoj` | 3.7 | Analyseer het ontwerpvoorstel juridisch | Maak ontwerp en stel vast | ontwerper | sho, bfh | aov |
| `aoc` | 3.8 | Analyseer het ontwerpvoorstel economisch | Maak ontwerp en stel vast | ontwerper | sho, bfh | aof, aov |
| `aof` | 3.9 | Analyseer het ontwerpvoorstel financieel | Maak ontwerp en stel vast | financier | aoc | aov |
| `aov` | 3.10 | Analyseer de ontwerpvoorstellen integraal | Maak ontwerp en stel vast | ontwerper | aoe, aot, aoj, aoc, aof | geen |
| `sgo` | 3.11 | Selecteer het gewenste ontwerpvoorstel | Maak ontwerp en stel vast | collectief | moa | bdo, cud, oud, igf |
| `ion` | 3.12 | Dien het ontwerpvoorstel in bij de netbeheerder | Maak ontwerp en stel vast | procesregisseur | geen | boi |
| `boi` | 3.13 | Toets het ontwerp met een inpassingstoets en koppel terug | Maak ontwerp en stel vast | netbeheerder | ion | bdo |
| `bdo` | 3.14 | Stel het definitieve ontwerp vast | Maak ontwerp en stel vast | collectief | sgo, boi | ixa, ils, ics, ich, aob, awv, agw |
| `bam` | 3.15 | Bepaal de benodigde aanpassingen aan de meters | Maak ontwerp en stel vast | ontwerper of CEMS leverancier | bcv | bmm |
| `cud` | 4.1 | Doe de CEMS-uitvraag met de juiste scope | Doe uitvragen voor CEMS en operator | procesregisseur | sgo | gca |
| `gca` | 4.2 | Maak een CEMS-aanbieding | Doe uitvragen voor CEMS en operator | CEMS leverancier | cud | bcv |
| `bcv` | 4.3 | Laat de CEMS-voorstellen beoordelen | Doe uitvragen voor CEMS en operator | procesregisseur | gca | scv, bam |
| `scv` | 4.4 | Selecteer het gewenste CEMS-voorstel | Doe uitvragen voor CEMS en operator | collectief | bcv | ils, ics, ich |
| `oud` | 4.5 | Doe de operator-uitvraag | Doe uitvragen voor CEMS en operator | procesregisseur | sgo | gov |
| `gov` | 4.6 | Maak een operatorvoorstel | Doe uitvragen voor CEMS en operator | operator | oud | bov |
| `bov` | 4.7 | Laat de operatorvoorstellen beoordelen | Doe uitvragen voor CEMS en operator | procesregisseur | gov | vrv, sov |
| `awv` | 5.1 | Analyseer voorstellen en voer kleine wijzigingen door | Pas het ontwerp aan | operator | bdo | twv |
| `agw` | 5.2 | Analyseer de grote wijzigingsvoorstellen | Pas het ontwerp aan | ontwerper | bdo | geen |
| `cgu` | 5.3 | Deel de goedgekeurde uitbreidingsplannen met de netbeheerder | Pas het ontwerp aan | ontwerper | geen | geen |
| `twv` | 5.4 | Toets de uitbreidingsplannen en koppel het resultaat terug | Pas het ontwerp aan | netbeheerder | awv | bwv |
| `bwv` | 5.5 | Beslis over de wijzigingsvoorstellen | Pas het ontwerp aan | collectief | twv | isw, ihw |
| `vrv` | 6.1 | Leg de rollen vast in overeenkomsten en contracten | Contracteer partijen | collectief | bov, mor | geen |
| `sov` | 6.2 | Selecteer het gewenste operatorvoorstel | Contracteer partijen | collectief | bov | bfe, tvv, aue |
| `igf` | 6.3 | Zet de gekozen financiering op | Contracteer partijen | financier | sgo | geen |
| `scc` | 6.4 | Contracteer de benodigde operatorspecialisaties | Contracteer partijen | operator | geen | ccg |
| `bmm` | 7.1 | Bestel de meteraanpassingen bij het meetbedrijf | Implementeer ontwerp | deelnemer | bam | imm |
| `imm` | 7.2 | Voer de meteraanpassingen uit of vervang de meter | Implementeer ontwerp | meetbedrijf | bmm | mac |
| `mac` | 7.3 | Sluit de hoofdmeters aan op het EMS of de gateways | Implementeer ontwerp | installateur | imm | geen |
| `ixa` | 7.4 | Plaats de benodigde extra assets | Implementeer ontwerp | installateur | bdo | geen |
| `ils` | 7.5 | Installeer de lokale sturingsoplossing bij elke deelnemer | Implementeer ontwerp | deelnemer of installateur of CEMS leverancier | bdo, scv | geen |
| `ics` | 7.6 | Installeer de CEMS-software met de regelstrategie | Implementeer ontwerp | CEMS leverancier | bdo, scv | dip |
| `ich` | 7.7 | Installeer de CEMS-hardware | Implementeer ontwerp | CEMS leverancier | bdo, scv | dip |
| `ccg` | 7.8 | Verwerk het contract in GOPACS | Implementeer ontwerp | operator | scc | geen |
| `isw` | 7.9 | Voer de benodigde softwarewijzigingen door | Implementeer ontwerp | CEMS leverancier | bwv | geen |
| `ihw` | 7.10 | Voer de benodigde hardwarewijzigingen door | Implementeer ontwerp | installateur | bwv | geen |
| `dip` | 8.1 | Voer het inbedrijfnameprotocol uit en bespreek de resultaten | Oplevering en inbedrijfname | operator | ics, ich | bac, bse |
| `bac` | 8.2 | Bevestig de acceptatie van het CEMS | Oplevering en inbedrijfname | technische hub beheerder | dip | bse, ubp, cbp |
| `bse` | 8.3 | Bevestig de start van de exploitatie van de energiehub | Oplevering en inbedrijfname | collectief | dip, bac | bsc, beh, bec, ebd, ebn, crc, crl, uhm, oaf, dca, gdd, vdd, idd, iod, ihm, vae, vaf, vad, whs, who, whw, whd, and, abd |
| `bsc` | 8.4 | Bevestig de start van het energiehub-contract | Oplevering en inbedrijfname | netbeheerder | bse | bnh, bcg, vah, whn |
| `bvr` | 9.1 | Bepaal de verantwoordelijkheden en rollen in de exploitatie | Bestuur en bewaak het systeem | collectief | geen | geen |
| `beh` | 9.2 | Bewaak het functioneren van de systemen van de energiehub | Bestuur en bewaak het systeem | operator | bse | geen |
| `bec` | 9.3 | Bewaak het functioneren van het CEMS | Bestuur en bewaak het systeem | operator | bse | geen |
| `ebd` | 9.4 | Escaleer zo nodig naar de deelnemers | Bestuur en bewaak het systeem | operator | bse | geen |
| `ebn` | 9.5 | Escaleer zo nodig naar de netbeheerder | Bestuur en bewaak het systeem | operator | bse | geen |
| `crc` | 9.6 | Regel continu het collectieve energiesysteem | Bestuur en bewaak het systeem | CEMS | bse | geen |
| `crl` | 9.7 | Regel continu het lokale energiesysteem van de deelnemer | Bestuur en bewaak het systeem | EMS | bse | geen |
| `uhm` | 9.8 | Lees continu de hoofdmeters uit | Bestuur en bewaak het systeem | EMS | bse | geen |
| `oaf` | 9.9 | Stem de onbalans af met de BSP | Bestuur en bewaak het systeem | CEMS | bse | geen |
| `dca` | 9.10 | Geef signalen door tussen het CEMS en de lokale assets | Bestuur en bewaak het systeem | gateway | bse | geen |
| `bnh` | 9.11 | Bewaak de netveiligheid van het netdeel van de hub | Bestuur en bewaak het systeem | netbeheerder | bsc | geen |
| `gdd` | 10.1 | Maak het day-ahead-draaiplan | Beheer gebruik en financiën | CEMS | bse | vdd |
| `vdd` | 10.2 | Stel het day-ahead-draaiplan vast | Beheer gebruik en financiën | operator | bse, gdd | idd, iod, ihm |
| `idd` | 10.3 | Voer het day-ahead-draaiplan uit | Beheer gebruik en financiën | deelnemer of EMS | bse, vdd | geen |
| `iod` | 10.4 | Voer de onbalansmarkt-acties uit het draaiplan uit | Beheer gebruik en financiën | operator | bse, vdd | geen |
| `ihm` | 10.5 | Voer de handelsmarkt-acties uit | Beheer gebruik en financiën | operator | bse, vdd | geen |
| `bcg` | 10.6 | Bewaak de contractgrenzen en behandel overschrijdingen | Beheer gebruik en financiën | netbeheerder | bsc | geen |
| `ubp` | 10.7 | Voer periodiek het beheerprotocol uit en deel de meetdata | Beheer gebruik en financiën | technische hub beheerder | bac | geen |
| `cbp` | 10.8 | Controleer periodiek het beheerprotocol en koppel terug | Beheer gebruik en financiën | netbeheerder | bac | geen |
| `vae` | 10.9 | Stel de energieafrekening voor de deelnemer op | Beheer gebruik en financiën | energieleverancier | bse | geen |
| `vah` | 10.10 | Stel de financiële afrekening voor de groep op | Beheer gebruik en financiën | netbeheerder | bsc | geen |
| `vaf` | 10.11 | Stel de afrekening van de voorfinanciering vast | Beheer gebruik en financiën | financier | bse | geen |
| `vad` | 10.12 | Stel de verrekening met de deelnemers vast | Beheer gebruik en financiën | operator | bse | geen |
| `bfe` | 10.13 | Bewaak de financiën van de energiehub | Beheer gebruik en financiën | hub administrateur | sov | geen |
| `tvv` | 11.1 | Toets veranderingen aan de uitgangspunten van het ontwerp | Doorontwikkeling van de hub | operator | sov | geen |
| `aue` | 11.2 | Lever de verwachte energievraag en uitbreidingsplannen aan | Doorontwikkeling van de hub | deelnemer | sov | geen |
| `whs` | 11.3 | Stel wijzigingen voor vanuit de werking van de hub-software | Doorontwikkeling van de hub | operator | bse | geen |
| `who` | 11.4 | Stel wijzigingen voor vanuit onderhoud aan de hub-hardware | Doorontwikkeling van de hub | operator | bse | geen |
| `whw` | 11.5 | Stel wijzigingen voor vanuit nieuwe wet- en regelgeving | Doorontwikkeling van de hub | operator | bse | geen |
| `whd` | 11.6 | Stel wijzigingen voor vanuit de eigen bedrijfsvoering | Doorontwikkeling van de hub | deelnemer | bse | geen |
| `whn` | 11.7 | Stel wijzigingen voor vanuit het netbeheer | Doorontwikkeling van de hub | netbeheerder | bsc | geen |
| `and` | 11.8 | Verwerk de aanmelding van een nieuwe deelnemer | Doorontwikkeling van de hub | operator | bse | geen |
| `abd` | 11.9 | Verwerk de afmelding van een bestaande deelnemer | Doorontwikkeling van de hub | operator | bse | geen |
| `aob` | 11.10 | Pas de ontwerpcriteria aan | Doorontwikkeling van de hub | collectief | bdo | geen |
