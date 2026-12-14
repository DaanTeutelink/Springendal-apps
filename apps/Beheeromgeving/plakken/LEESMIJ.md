# Plakken: stap 2 — kolom Wachtwoord is weg

De kolom `Wachtwoord` is uit `CORE_GebruikersToegang` verwijderd. De app haalde die kolom nog weg met
`DropColumns(...)`; nu de kolom niet meer bestaat, geeft dat een fout. Op 8 plekken verandert:

```
DropColumns(CORE_GebruikersToegang, Wachtwoord)
```
in
```
CORE_GebruikersToegang
```

| Scherm | Control | Eigenschap |
|---|---|---|
| scrDashboard | scrDashboard (het scherm zelf) | OnVisible |
| scrDashboard | icnRefreshDb | OnSelect |
| scrGebruikers | scrGebruikers (het scherm zelf) | OnVisible |
| scrGebruikers | icnRefreshGeb | OnSelect |
| scrGebruikers | btnPSaveGeb | OnSelect |
| scrOrganisatieDetail | scrOrganisatieDetail (het scherm zelf) | OnVisible |
| scrOrganisaties | scrOrganisaties (het scherm zelf) | OnVisible |
| scrOrganisaties | icnRefreshOrg | OnSelect |

**Tip:** de App checker (stethoscoop rechtsboven) toont deze 8 plekken als fout. Klik er een aan,
pas de tekst aan in de formulebalk (of gebruik daar *Find and replace*), en ga door naar de volgende.

Daarna: publiceren en testen (dashboard laadt, Gebruikers & toegang toont gebruikers, opslaan werkt).
Stap 1 (inloggen) staat in de geschiedenis van `main`.
