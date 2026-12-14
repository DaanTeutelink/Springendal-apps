If(
    IsBlank(Trim(txtFGebruikerNaamGeb.Text)),
    Notify("Naam is verplicht.", NotificationType.Error),
    IsBlank(Trim(txtFGebruikerEmailGeb.Text)),
    Notify("E-mailadres (login) is verplicht.", NotificationType.Error),
    IsBlank(ddFRolGeb.Selected.Value),
    Notify("Rol is verplicht.", NotificationType.Error),
    !IsMatch(Trim(txtFGebruikerEmailGeb.Text), Match.Email),
    Notify("Vul een geldig e-mailadres in.", NotificationType.Error),
    CountRows(Filter(colGebruikers, Lower(GebruikerEmail) = Lower(Trim(txtFGebruikerEmailGeb.Text)), ID <> Coalesce(locSelID, -1))) > 0,
    Notify("Er bestaat al een gebruiker met dit e-mailadres.", NotificationType.Error),
IfError(
    With(
        {
            r: Patch(
                CORE_GebruikersToegang,
                If(locMode = "new", Defaults(CORE_GebruikersToegang), LookUp(CORE_GebruikersToegang, ID = locSelID)),
                {
                    GebruikerNaam: Trim(txtFGebruikerNaamGeb.Text),
    GebruikerEmail: Lower(Trim(txtFGebruikerEmailGeb.Text)),
    Rol: ddFRolGeb.Selected,
    Actief: ddFActiefGeb.Selected.Value = "Ja",
    Title: If(locMode = "new", Text(Coalesce(Max(colGebruikers, ID), 0) + 1), LookUp(colGebruikers, ID = locSelID).Title)
                }
            )
        },
        ClearCollect(colGebruikers, DropColumns(CORE_GebruikersToegang, Wachtwoord));
        UpdateContext({locSelID: r.ID})
    ),
    Notify("Opslaan is mislukt: " & FirstError.Message, NotificationType.Error),
    UpdateContext({locMode: "edit", locConfirm: false});
    Notify("Opgeslagen.", NotificationType.Success)
)
)
