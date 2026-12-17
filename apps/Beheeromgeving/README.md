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
| `scrITMeldingen.pa.yaml` | IT-meldingen (menu-ID 18, alleen Beheerder) — **VOORSTEL, nog niet getest** |
| `scrWerkplekken.pa.yaml` | Werkplekken (menu-ID 19, alleen Beheerder) — **VOORSTEL, nog niet getest** |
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

## IT-meldingen en Werkplekken (VOORSTEL, branch `beheeromgeving/it-meldingen-werkplekken`)
Ontwerp: `projects/it-meldingen/design.md` (dev-team), §1b, §5 en §5b. Niets hiervan is getest in Studio.
Melden zelf gaat via Microsoft Forms + een flow (niet in deze app); deze app behandelt de meldingen.

### Nieuwe schermen
| Scherm | Menu | Wat |
|---|---|---|
| `scrITMeldingen` | ID 18 "IT-meldingen" (icoon Monitor), sectie Beheer | Lijst met meldingen (standaard "Open", Kan niet werken eerst, dan oudste eerst), filters status / werkplek / categorie / zoeken op titel, detailpaneel met Status en Oplossing, knoppen Opslaan, Opgelost, Geen actie, Heropenen, Verwijderen (met bevestiging), eerdere meldingen van dezelfde werkplek |
| `scrWerkplekken` | ID 19 "Werkplekken" (icoon MapPin), sectie Beheer | Lijst, filters vestiging / "Alleen actieve" of "Ook inactieve" / zoeken, paneel Nieuw en Bewerken met validatie (code verplicht, 2-20 tekens hoofdletters/cijfers/streepje, uniek). **Geen verwijderknop**: uitzetten met Actief = Nee |

Beide menu-items staan in `nfNavBasis` (`App.pa.yaml`) met `Rollen: "Beheerder"`; de navigatieregels `18` en `19`
staan in alle schermen. Het menu-item VAW-registraties (ID 8) is ongewijzigd. De schermen sturen een
niet-Beheerder in `OnVisible` terug naar `scrDashboard`; dat is alleen een app-beperking. De echte beveiliging is de
lijstmachtiging.

### Databronnen
| Bron in de app | Lijst (SharePoint, site KlantData) | Status |
|---|---|---|
| `VAW_Werkplekken` | `CORE_Werkplekken` (titel gewijzigd 2026-12-15) | bestaat al in de app; schermen gebruiken deze naam. Kolommen `WerkplekCode`, `Vestiging`, `Actief`, `Plaatsomschrijving` zijn nieuw: **vernieuw de bron** |
| `IT_Meldingen` | `IT_Meldingen` | **NIEUW, nog niet in de app: eigenaar voegt toe** |

Kolommen `IT_Meldingen`: `Title`, `Werkplek` (lookup, gebruikt als `.Id`/`.Value`), `WerkplekCodeIngevuld`,
`Categorie` (keuze), `Omschrijving`, `Urgentie` (keuze), `Status` (keuze), `Oplossing`, `DatumOpgelost`, `ResponseId`,
plus `Created`. Keuzekolommen worden gelezen en geschreven als `.Value`.

### Rechten
- `IT_Meldingen`: alleen **SPR Beheer** (Bijdragen), overname stoppen; andere groepen geen toegang (design §4).
- `CORE_Werkplekken`: SPR Beheer Bijdragen, SPR Operationeel Lezen.
- Menu en scherm alleen voor rol Beheerder is een app-beperking; zonder lijstrecht ziet iemand ook zonder app niets.
- `Omschrijving` en `Oplossing` zijn vrije tekst: kans op toevallige namen. Geen Power BI-dataset voor brede groepen.

### Wat de eigenaar in Studio moet doen
1. Open de app in Power Apps Studio (code view) op een **kopie** of testomgeving; haal de branch op en plak/laad de `.pa.yaml`-bestanden.
2. Gegevens → Gegevens toevoegen → SharePoint → site KlantData → lijst **`IT_Meldingen`**. Controleer dat de bron `IT_Meldingen` heet.
3. Vernieuw de bron `VAW_Werkplekken` (Gegevens → ... → Vernieuwen) zodat de nieuwe kolommen zichtbaar worden. Controleer onder welke naam de bron nu staat:
   - heet hij nog `VAW_Werkplekken`: niets doen (de schermen gebruiken deze naam);
   - heet hij `CORE_Werkplekken`: vervang `VAW_Werkplekken` door `CORE_Werkplekken` in `scrITMeldingen` en `scrWerkplekken` (zoeken en vervangen).
4. Controleer de formulefouten en delegatiewaarschuwingen (zie hieronder), publiceer pas na het testplan.
5. Vul vooraf `Actief` = Ja, `Vestiging` en `WerkplekCode` bij de bestaande werkplekken. Zolang `Actief` leeg is, staan ze niet in de lijst "Alleen actieve".

### TE VERIFIËREN in Studio
- Databronnaam voor de werkplekken (`VAW_Werkplekken` of `CORE_Werkplekken`, zie stap 3). In de repo staat de bron nergens in `src/`: de naam komt uit de README-export.
- Delegatie: `Filter(IT_Meldingen, Status.Value = "...")`, `Created >= DateAdd(...)` en `Filter(VAW_Werkplekken, Actief = true)` horen delegeerbaar te zijn. Het filter op de lookup `Werkplek.Id = ...` (eerdere meldingen per werkplek) is **niet zeker**; zie je een blauwe waarschuwing, dan is de terugval: eerst op `Status` filteren en de werkplek lokaal filteren (past bij < 5000 meldingen). `Filter(VAW_Werkplekken, ID > 0)` (alle plekken, alleen bij "Ook inactieve") is bewust: de lijst is klein.
- Gegevensrijlimiet: `ClearCollect` haalt maximaal de ingestelde limiet (standaard 500) op. `scrITMeldingen` toont een waarschuwing (Notify) als de lijst 500 rijen bereikt; staat de limiet anders ingesteld, pas dan het getal 500 in de formules aan. Bij meer meldingen: limiet naar 2000 of strakker filteren.
- Aanbeveling: zet in SharePoint een **index op `Created`** van `IT_Meldingen`, voor het filter "Alle" (laatste 12 maanden) bij een groeiende lijst.
- `colWerkplekken` bevat **alle** plekken (`ID > 0`, de lijst is klein) zodat lookups ook inactieve plekken tonen; alleen de werkplek-keuzelijst toont de actieve.
- Eerdere meldingen per werkplek: filter alleen op `Werkplek.Id`, de 6 nieuwste worden opgehaald en de eigen melding wordt lokaal verwijderd (geen `ID <>` in de bronfilter).
- Gemengde tabeltypen in `Ungroup(Table({G: ["Open"]}, {G: Choices(...)}, ...), G)` (status- en categoriefilter in `scrITMeldingen`, vestigingsfilter in `scrWerkplekken`): controleer of dit zonder fout werkt. Zo niet, bouw de lijst met `Table({Value: "Open"}, ...)` en `Choices()` via `Ungroup`/`Collect`.
- Uniekheidscontrole code in `scrWerkplekken`: `LookUp(VAW_Werkplekken, WerkplekCode = x && ID <> wpSelID)` kan een delegatiewaarschuwing geven. Dat is hier geen probleem: de lijst heeft enkele tientallen plekken, ver onder de limiet, en SharePoint dwingt uniek ook zelf af (instelling "Unieke waarden" op `WerkplekCode`).
- Filter in de status-keuzelijst "Alle" toont alleen de laatste 12 maanden (bewust, design §5).
- Schrijven naar een keuzekolom met `{Value: "..."}` en leegmaken van `DatumOpgelost` met `Blank()`. Wordt `DatumOpgelost` bij Heropenen niet leeg, controleer dan de app-instelling "Foutbeheer op formuleniveau" (Instellingen > Updates) en de foutmelding.
- Boolean-filter `Actief = true` op een Ja/Nee-kolom van SharePoint.
- Weergave van de dropdowns met `Items.Value` (zelfde patroon als `scrGebruikers`).
- KPI "Open IT-meldingen" op `scrDashboard` is **niet** gebouwd (design: "mag").
- Aantal open meldingen per werkplek in `scrWerkplekken` is **niet** gebouwd (design: alleen als delegatie het toelaat).
- Merge-opmerking: de branch `beheeromgeving/readme-core-werkplekken` wijzigt ook deze README; bij samenvoegen kan een klein conflict ontstaan.

### Testplan `scrITMeldingen` (met fictieve testmeldingen, bijv. werkplek `TEST-01`)
| Stap | Verwacht |
|---|---|
| 1. Log in als Beheerder, open "IT-meldingen" in het menu | Menu-item staat in sectie Beheer, scherm toont open meldingen, "Kan niet werken" bovenaan, verder oudste eerst |
| 2. Log in als Relatiebeheerder of Operationeel | Menu-item ontbreekt; bij een rechtstreekse navigatie volgt terugsturen naar het dashboard |
| 3. Filter Status = Opgelost, daarna Alle | Alleen opgeloste meldingen; "Alle" toont de laatste 12 maanden en de teller zegt dat |
| 4. Filter werkplek "Onbekende werkplek" | Alleen meldingen zonder werkplek; de subregel toont de ingevulde code |
| 5. Zoek op het begin van een titel | Lijst beperkt zich; wissen herstelt de lijst |
| 6. Klik een melding | Paneel toont Gemeld, Werkplek, Categorie en urgentie, Omschrijving (alleen lezen), Status, Oplossing en eerdere meldingen van dezelfde werkplek |
| 7. Zet Status op In behandeling, vul Oplossing, Opslaan | Melding "Opgeslagen."; in SharePoint zijn Status en Oplossing bijgewerkt |
| 8. Klik Opgelost | Melding verdwijnt uit "Open"; in SharePoint Status = Opgelost en `DatumOpgelost` gevuld |
| 9. Kies filter Opgelost, open de melding, Heropenen | Status = In behandeling, `DatumOpgelost` leeg |
| 10. Klik Geen actie | Status = Geen actie, `DatumOpgelost` gevuld |
| 11. Verwijderen, eerste klik | Knop wordt Bevestig; pas bij de tweede klik wordt de melding verwijderd |
| 12. Zet het netwerk uit en klik Opslaan | Rode melding "Opslaan is mislukt: ..."; geen stille fout |
| 13. Controleer met een account zonder lijstrecht (geen SPR Beheer) | Geen toegang tot de lijst in SharePoint (echte beveiliging) |

### Testplan `scrWerkplekken`
| Stap | Verwacht |
|---|---|
| 1. Open "Werkplekken" als Beheerder | Lijst met actieve plekken, gesorteerd op vestiging, dan code |
| 2. Kies "Ook inactieve" | Ook plekken met Actief = Nee (of leeg) staan erbij, met chip Inactief |
| 3. Filter vestiging Ootmarsum, zoek op beginletters van een code | Lijst beperkt zich |
| 4. Nieuwe werkplek zonder naam / code / vestiging, Opslaan | Per ontbrekend veld een rode melding; er wordt niets opgeslagen |
| 5. Code `test 1` of een code met kleine letters of spaties | Kleine letters worden hoofdletters; spaties geven de melding over het patroon |
| 6. Nieuwe werkplek `TEST-01`, Ootmarsum, Actief Ja, Opslaan | "Opgeslagen."; plek staat in de lijst en in SharePoint |
| 7. Nog een plek met dezelfde code | Melding "Deze werkplekcode bestaat al." |
| 8. Bewerk `TEST-01`: zet Actief op Nee, Opslaan | Eerst waarschuwing en knop "Bevestig"; na bevestigen opgeslagen, plek verdwijnt uit "Alleen actieve" |
| 9. Controleer dat er geen verwijderknop is | Klopt |
| 10. Open het scherm als niet-Beheerder | Terug naar het dashboard |
