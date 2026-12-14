#!/usr/bin/env python3
"""Haal de .pa.yaml-broncode uit een .msapp en zet die in apps/<AppNaam>/src/.

Alleen bestanden onder Src/ met de extensie .pa.yaml worden gekopieerd. Andere inhoud
(afbeeldingen, ingesloten data, verbindingen) wordt alleen opgesomd en NIET gekopieerd,
omdat die persoonsgegevens of verbindingsinformatie kan bevatten.

Gebruik:  python3 scripts/msapp_uitpakken.py _import/MijnApp.msapp MijnApp
Maakt geen verbinding met Power Apps of SharePoint.
"""
import shutil
import sys
import zipfile
from pathlib import Path, PurePosixPath

REPO = Path(__file__).resolve().parent.parent


def main() -> int:
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    msapp, app = Path(sys.argv[1]), sys.argv[2]
    if not msapp.is_file():
        print(f"Bestand niet gevonden: {msapp}")
        return 1
    if not app.replace("-", "").replace("_", "").isalnum():
        print("AppNaam mag alleen letters, cijfers, - en _ bevatten.")
        return 1

    with zipfile.ZipFile(msapp) as z:
        names = z.namelist()
        yaml = [n for n in names
                if n.replace("\\", "/").startswith("Src/") and n.endswith(".pa.yaml")]
        if not yaml:
            print("Geen Src/*.pa.yaml gevonden in deze .msapp. Gebruik manier B (per scherm kopiëren).")
            return 1

        dest = REPO / "apps" / app / "src"
        if dest.exists():
            shutil.rmtree(dest)  # src/ is altijd een volledige kopie van de laatste export
        for n in yaml:
            rel = PurePosixPath(n.replace("\\", "/")).relative_to("Src")
            if ".." in rel.parts:
                print(f"Overgeslagen (ongeldig pad): {n}")
                continue
            target = dest.joinpath(*rel.parts)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(z.read(n))

        overig = sorted(set(names) - set(yaml))
        print(f"{len(yaml)} .pa.yaml-bestanden -> {dest.relative_to(REPO)}")
        print(f"{len(overig)} andere bestanden NIET gekopieerd, o.a.:")
        for n in overig[:25]:
            print(f"  - {n}")
        if len(overig) > 25:
            print("  - ...")
    print("Controleer de bestanden op persoonsgegevens vóór de commit.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
