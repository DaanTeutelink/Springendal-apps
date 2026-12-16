# Beheeromgeving (SPR_Beheeer_App)

Kennisbasis §7. Centrale beheerapp: organisaties, locaties, afdelingen, gebruikers,
extra bestellingen, leveringen en dashboard.

- **Status:** BEVESTIGD (bestaande app, export 2026-12-14), nog niet in gebruik
- **Team mag eraan werken:** ja
- **Bron:** `src/` = de map `Src/` uit de `.msapp`-export. Wijzigingen via een branch.

## Schermen
| Bestand | Scherm |
|---|---|
| `Scr_Login.pa.yaml` | Inloggen |
| `scrDashboard.pa.yaml` | Dashboard |
| `scrOrganisaties.pa.yaml`, `scrOrganisatieDetail.pa.yaml` | Organisaties |
| `scrLocaties.pa.yaml` | Klantlocaties |
| `scrAfdelingen.pa.yaml` | Klantafdelingen |
| `scrGebruikers.pa.yaml` | Gebruikers en rollen |
| `scrExtraBestellingen.pa.yaml`, `scrExtraArtikelen.pa.yaml` | Extra bestellingen |
| `scrLeveringen.pa.yaml` | Leveringen |
| `Components/cmpKPI.pa.yaml` | KPI-component |
| `App.pa.yaml` | App-eigenschappen en formules |

## Databronnen (namen uit de export, SharePoint)
Organisaties · KlantenLocaties · KlantAfdelingen · CORE_GebruikersToegang ·
Extra Bestellingen · Extra te bestellen artikelen · ExtraBestellingRegels ·
VAW_Artikelen · VAW_Werkplekken · VAW_Registraties ·
Transport_Ritten · Transport_RitStops · Transport_Afmeldingen

Let op: de lijst `VAW_Werkplekken` heet sinds 2026-12-15 **`CORE_Werkplekken`** (alleen de titel is gewijzigd;
URL en lijst-ID zijn gelijk). In de app heet de databron nog `VAW_Werkplekken` tot de databronnen in Studio
worden vernieuwd. De schermen `scrITMeldingen` en `scrWerkplekken` gebruiken deze bron; zie het testplan
van die schermen voor wat je doet als de bron na het vernieuwen `CORE_Werkplekken` heet.

Statische voorbeeldbronnen (kunnen waarschijnlijk weg): CustomGallerySample, ComboBoxSample, DropDownSample.
