#!/usr/bin/env python3
"""Regénère data/cards.json et data/versions.json depuis le Google Sheet RaveMaster_Liste_V4.

Usage :
  python3 tools/sheet_vers_json.py                 # télécharge les onglets Cartes et Variantes (Sheet partagé par lien)
  python3 tools/sheet_vers_json.py Cartes.csv Variantes.csv   # ou à partir d'exports CSV

Onglet Cartes : CardID, Nom, Type, Scène / genre, Période, Statut, Question, Bonne réponse, Mauvaise 1, Mauvaise 2, Mauvaise 3
Onglet Variantes : VersionID, CardID, Nom (formule, ignorée), Rareté, Nom de variante, Anecdote, ❤️, Disponible
"""
import csv, io, json, sys, urllib.parse, urllib.request
from pathlib import Path

SHEET_ID = "1JSV-AgCEQZc6YUNDLDdRxXsxtTpvjEQHzzK0PTAv1FA"
ROOT = Path(__file__).resolve().parent.parent
CARD_FIELDS = ["CardID", "Nom", "Type", "Scène / genre", "Période", "Statut",
               "Question", "Bonne réponse", "Mauvaise 1", "Mauvaise 2", "Mauvaise 3"]
VERSION_FIELDS = ["VersionID", "CardID", "Rareté", "Nom de variante", "Anecdote", "❤️", "Disponible"]


def read_rows(source):
    if source.startswith("sheet:"):
        tab = source[6:]
        url = (f"https://docs.google.com/spreadsheets/d/{SHEET_ID}/gviz/tq?tqx=out:csv&sheet="
               + urllib.parse.quote(tab))
        text = urllib.request.urlopen(url).read().decode("utf-8")
    else:
        text = Path(source).read_text(encoding="utf-8-sig")
    return [r for r in csv.DictReader(io.StringIO(text)) if (r.get("CardID") or "").strip()]


def clean(value):
    value = (value or "").strip()
    return value or None


def as_int(value):
    value = (value or "").strip()
    return int(value) if value.lstrip("-").isdigit() else clean(value)


def main(cards_src="sheet:Cartes", versions_src="sheet:Variantes"):
    cards = []
    for row in read_rows(cards_src):
        card = {k: clean(row.get(k)) for k in CARD_FIELDS}
        card["Période"] = as_int(row.get("Période"))
        cards.append(card)
    versions = []
    for row in read_rows(versions_src):
        version = {k: clean(row.get(k)) for k in VERSION_FIELDS}
        version["❤️"] = as_int(row.get("❤️"))
        versions.append(version)
    known = {c["CardID"] for c in cards}
    orphans = [v["VersionID"] for v in versions if v["CardID"] not in known]
    if orphans:
        sys.exit(f"Variantes sans carte : {', '.join(orphans[:10])}")
    for name, data in (("cards.json", cards), ("versions.json", versions)):
        (ROOT / "data" / name).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{len(cards)} cartes et {len(versions)} variantes écrites dans data/")


if __name__ == "__main__":
    main(*sys.argv[1:3])
