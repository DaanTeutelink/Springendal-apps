# Plakken: rol Operationeel koppelen

Keuze `Operationeel` is toegevoegd aan kolom `Rol` in `CORE_GebruikersToegang`.
In **App → Formulas** komt in de `Switch` van `gblRol` één regel bij:

```
"Operationeel", "Operationeel",
```

direct onder `"Relatiebeheer", "Relatiebeheerder",`. Of plak het hele bestand `App.Formulas.fx` in App → Formulas.

Let op: de tekst moet **precies** gelijk zijn aan de keuze in SharePoint (hoofdletter O).

**Wat Operationeel ziet:** Dashboard, Leveringen en VAW-registraties (alleen bekijken).

**Testen:** zet een testgebruiker (of tijdelijk jezelf) op rol Operationeel, publiceer, open de app:
begroeting toont "· Operationeel" en het menu toont alleen die drie onderdelen.
