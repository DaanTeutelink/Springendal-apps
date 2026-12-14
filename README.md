# Springendal-apps

Broncode (`.pa.yaml`) van de canvas apps van Wasserij Springendal.
Hier werkt het dev-team aan wijzigingen. De eigenaar kopieert de code zelf naar Power Apps.

> **Er is geen directe koppeling met Power Apps.** Wat hier staat, is pas live als de eigenaar
> het in Power Apps Studio heeft geplakt, getest en gepubliceerd.

## Mappen
```
apps/<AppNaam>/
  README.md     ← status, databronnen (SharePoint-lijsten), schermen, open punten
  src/          ← kopie van de map Src/ uit de .msapp (App.pa.yaml, schermen, componenten)
docs/werkwijze.md   ← hoe code heen en terug gaat
scripts/            ← hulpscripts (alleen lokaal, geen verbinding met de tenant)
_import/            ← inbox voor .msapp-bestanden (gaat NIET mee in git)
```

## Apps
| App | Map | Status | Mag het team aan werken |
|---|---|---|---|
| Beheeromgeving (SPR_Beheeer_App) | `apps/Beheeromgeving/` | BEVESTIGD, nog niet in gebruik | ja |
| Chauffeursapp | `apps/Chauffeursapp/` | BEVESTIGD, in gebruik op tablets | ja |

## Spelregels
- **Geen persoonsgegevens** in deze repo: geen namen, adressen, telefoonnummers of e-mailadressen
  van bewoners, klanten of medewerkers. Ook niet als voorbeeld of testwaarde.
- **Geen secrets**: geen wachtwoorden, tenant-ID's, client-ID's of API-keys.
- `main` = wat live staat in Power Apps. Wijzigingen gaan via een branch (`<app>/<onderwerp>`).
  De eigenaar merget pas na zijn eigen test.
- Lijst- en kolomnamen komen uit de schema-export (dev-team `kennis/schema/`), nooit verzonnen.
- Naamgeving: volg de bestaande app. Nieuwe onderdelen: zie `standaarden/power-platform.md` in het dev-team.
