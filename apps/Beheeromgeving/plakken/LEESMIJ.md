# Plakken: stap 1 inloggen met Microsoft-account

Deze bestanden zijn uit `src/` gehaald, zonder YAML-inspringing, zodat je ze direct kunt plakken.
Open een bestand op GitHub en klik op **Copy raw file** (rechtsboven).

**Vooraf:** maak een kopie van de app (Bestand → Opslaan als).

| Volgorde | Wat | Waar in Power Apps Studio |
|---|---|---|
| A | Scr_Login opschonen (zie hieronder) | Scherm `Scr_Login` |
| B | `1-App.Formulas.fx` | `App` → eigenschap **Formulas** (alles vervangen) |
| C | `2-App.OnStart.fx` | `App` → **OnStart** (alles vervangen) |
| D | `3-App.StartScreen.fx` | `App` → **StartScreen** |
| E | `4-scrGebruikers.btnPSaveGeb.OnSelect.fx` | Scherm `scrGebruikers` → knop `btnPSaveGeb` → **OnSelect** |
| F | Groep `grpFWachtwoordGeb` verwijderen | Scherm `scrGebruikers` (in het formulier) |

**A eerst**, want `Scr_Login` zet nu nog `gblRol` met `Set()`. Zolang dat er staat, geeft Studio
een fout bij B (een naam kan niet tegelijk variabele en named formula zijn).

## A. Scr_Login opschonen
1. Scherm `Scr_Login` → **OnVisible**: alles weghalen (leeg laten).
2. Verwijder de controls: `lblEmail_2`, `txtEmail_2`, `lblPassword_2`, `txtPassword_2`,
   `IconViewPassword_2`, `btnLogin_2`.
3. `lblWelcome_3` → Text: `"Geen toegang"`
4. `lblSubtitle_3` → Text: `"Je account heeft (nog) geen toegang tot het beheerplatform, of je account is niet actief."` · Height: `72`
5. `lblAccess_2` → Text: `"Toegang nodig? Neem contact op met ICT en noem het account hierboven."` · Y: `268`
6. Optioneel: label toevoegen met Text `User().Email` (Y `224`), zodat de gebruiker ziet met welk account hij is ingelogd.
7. `cntLoginCard_2` → Height: `340`

**Sneller:** verwijder `cntLoginCard_2` (met alles erin), klik met rechts op `cntroot` → **Plakken**
met de inhoud van `5-Scr_Login.cntLoginCard_2.yaml`. Dan staan alle teksten en het account-label goed.
Zet `Scr_Login` daarna bovenaan de schermlijst (… → Move up).

Volledig voorbeeld van het scherm: `../src/Scr_Login.pa.yaml`.

Daarna: **publiceren** en testen volgens het testplan in de oplevering (StartScreen werkt niet tijdens bewerken in Studio).
