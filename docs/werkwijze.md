# Werkwijze: code heen en terug

## 1. Een app toevoegen of bijwerken (Power Apps → git)

**Manier A: de hele app tegelijk (voorkeur)**
1. Open de app in Power Apps Studio.
2. Kies **Bestand → Opslaan als → Deze computer**. Je krijgt een `.msapp`-bestand.
3. Zet het bestand in `_import/` op de NUC (bijvoorbeeld met `scp`).
4. Het dev-team draait: `python3 scripts/msapp_uitpakken.py _import/<bestand>.msapp <AppNaam>`
   Het script neemt **alleen** `.pa.yaml`-bestanden over naar `apps/<AppNaam>/src/`.
   Andere inhoud (afbeeldingen, ingesloten data) wordt alleen opgesomd, niet gekopieerd.
5. Het dev-team controleert op persoonsgegevens, commit op `main` en verwijdert de `.msapp`.

> TE VERIFIËREN: bevat de `.msapp` een map `Src/` met `.pa.yaml`? Het script meldt het als die ontbreekt.
> Dan gebruiken we manier B.

**Manier B: per scherm**
1. Klik in Studio met rechts op het scherm → **Code weergeven** → **Kopiëren**.
2. Plak de code in `apps/<AppNaam>/src/<Schermnaam>.pa.yaml`.

## 2. Wijzigen (dev-team)
- Altijd op een nieuwe branch: `<app>/<onderwerp>`, bijvoorbeeld `extra-bestellingen/popup-artikelen`.
- Kleine, testbare stappen. In het commitbericht staat welke bestanden je moet plakken.
- Het dev-team pusht de branch. Op GitHub zie je precies wat er veranderd is.

## 3. Terugzetten (git → Power Apps, door de eigenaar)
1. Open het gewijzigde bestand op GitHub en klik op de **kopieerknop** (Copy raw file).
2. Plak het in Studio:
   - **Formules van de app** (`App.pa.yaml`, eigenschap `Formulas`): plak de inhoud in `App.Formulas`.
   - **Scherm of control**: plak via de code view.
   > TE VERIFIËREN: hoe plakken over een bestaand scherm werkt, verschilt per versie van Studio.
   > We testen dit bij de eerste app op één klein scherm en zetten het resultaat hier.
3. Test de app en publiceer.
4. Merge de branch naar `main` als alles werkt. Gaat er iets mis? Laat de branch staan en geef
   de foutmelding door aan het dev-team.

## 4. Gelijk houden
Heb je zelf iets in Studio veranderd? Exporteer de app opnieuw (stap 1), zodat `main` gelijk blijft
aan wat live staat. Anders werkt het dev-team met een oude versie.
