# Chauffeursapp

Kennisbasis §9. App op de tablets in de vrachtwagens: kies de vestiging, de rit van de dag
en meld per stop af wanneer de levering geleverd is.

- **Status:** BEVESTIGD (bestaande app, export 2026-12-14), in gebruik op de tablets
- **Team mag eraan werken:** ja
- **Bron:** `src/` = de map `Src/` uit de `.msapp`-export. Wijzigingen via een branch.
- **Inloggen:** de app kijkt niet naar gebruikers of rollen. Wie de app opent, ziet alles waar
  het account op de tablet recht op heeft.

## Schermen
| Bestand | Scherm |
|---|---|
| `Scr_LocationChoice.pa.yaml` | Vestiging kiezen (Ootmarsum / Vroomshoop) |
| `Scr_RittenChoice.pa.yaml` | Dag en rit kiezen, stops van de rit bekijken |
| `Scr_Rit.pa.yaml` | Rit rijden: stop voor stop, route, levervenster, afmelden |
| `App.pa.yaml` | App-eigenschappen (geen formules) |

## Databronnen en wat de app ermee doet
| Lijst (KlantData) | Lezen | Toevoegen | Wijzigen | Verwijderen | Waar |
|---|---|---|---|---|---|
| Transport_Ritten | ja | – | – | – | alle schermen |
| Transport_RitStops | ja | – | – | – | Scr_RittenChoice, Scr_Rit |
| Transport_Afmeldingen | ja | ja (afmelden) | – | ja (ongedaan maken) | Scr_Rit |
| KlantenLocaties | ja | – | – | – | Scr_Rit (naam, plaats, levervenster, transportopmerking) |
| Organisaties | ja | – | – | – | Scr_Rit: naam van de relatiebeheerder |

Statische voorbeeldbron (kan waarschijnlijk weg): CustomGallerySample.

## Bevindingen (analyse 2026-12-14)
1. **Relatiebeheerder blijft in de app** (keuze eigenaar 2026-12-14). De app leest die naam uit
   Organisaties, dus SPR Chauffeurs krijgt daar **Lezen**. Organisaties bevat alleen naam, ID,
   relatiebeheerder en status: geen gevoelige kolommen.
2. **De app schrijft niet in Transport_Ritten en Transport_RitStops.** De tabel geeft SPR Chauffeurs daar
   Bijdragen. Lezen is genoeg (minste rechten).
3. **Transport_Afmeldingen: Bijdragen is nodig**, ook voor verwijderen (knop "ongedaan maken").
4. **Gedeeld account:** een afmelding laat niet zien welke tablet of wagen hem deed. Prima voor nu;
   wil je dat later wel weten, dan een keuzeveld wagen/kenteken (geen namen).
5. **Delegatie:** `ClearCollect(Transport_RitStops)` haalt de hele lijst op (nu 119 items; grens 2000).
   `Filter(Transport_RitStops, Rit.Value = ...)` filtert op een opzoekveld: TE VERIFIËREN of SharePoint
   dat delegeert. Geen probleem zolang de lijsten klein blijven.
6. **Huisstijl:** "geleverd" gebruikt groen (`RGBA(22, 163, 74, 1)`). Als statuskleur te verdedigen,
   maar geen huisstijlkleur. Eventueel vervangen door Springendal-blauw.
7. **Privacy:** geen vaste namen, telefoonnummers of e-mailadressen in de code gevonden (pii_scan: groen).
