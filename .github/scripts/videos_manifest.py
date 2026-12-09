#!/usr/bin/env python3
"""Tient à jour videos/videos.json : la liste des vidéos lue par l'appli Sapiomo.

Chaque fichier de videos/ doit s'appeler JJ-mois_sujet.mp4, par exemple
  09-dec_premiere-souris.mp4
Mois : jan, fev, mar, avr, mai, juin, juil, aou, sep, oct, nov, dec.

L'année est déduite à l'ajout (une vidéo peut être préparée jusqu'à ~2 mois à l'avance) ;
l'appli n'affiche une vidéo qu'à partir de sa date. Les vidéos déjà listées gardent leur date.
Optionnel : "event": "MM-JJ-categorie" pour forcer la fiche liée (sinon l'appli la devine).
"""
import datetime as dt
import json
import os
import re
import sys
import unicodedata

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
DIR = os.path.join(ROOT, "videos")
MANIFEST = os.path.join(DIR, "videos.json")
MONTHS = {"jan": 1, "janv": 1, "fev": 2, "fevr": 2, "feb": 2, "mar": 3, "mars": 3, "avr": 4, "apr": 4,
          "mai": 5, "may": 5, "juin": 6, "jun": 6, "juil": 7, "jul": 7, "aou": 8, "aout": 8, "aug": 8,
          "sep": 9, "sept": 9, "oct": 10, "nov": 11, "dec": 12}
NAME = re.compile(r"^(\d{1,2})-([a-z]+)_(.+)\.mp4$")


def ascii_lower(text):
    return unicodedata.normalize("NFKD", text.lower()).encode("ascii", "ignore").decode()


def infer_date(day, month, today):
    """Année la plus plausible : au plus ~10 mois dans le passé, ~2 mois dans le futur."""
    for year in (today.year - 1, today.year, today.year + 1):
        try:
            d = dt.date(year, month, day)
        except ValueError:
            continue
        if -310 <= (d - today).days <= 62:
            return d
    return dt.date(today.year, month, day)


def main():
    today = dt.date.today()
    old = {}
    if os.path.exists(MANIFEST):
        for v in json.load(open(MANIFEST, encoding="utf-8")).get("videos", []):
            old[v["file"]] = v
    videos, problems = [], []
    for name in sorted(os.listdir(DIR)):
        if not name.lower().endswith(".mp4"):
            continue
        if name in old:
            videos.append(old[name])
            continue
        m = NAME.match(ascii_lower(name))
        if not m or m.group(2) not in MONTHS:
            problems.append(name)
            continue
        date = infer_date(int(m.group(1)), MONTHS[m.group(2)], today)
        videos.append({"file": name, "date": date.isoformat()})
    videos.sort(key=lambda v: (v["date"], v["file"]), reverse=True)
    json.dump({"videos": videos}, open(MANIFEST, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{len(videos)} vidéos dans la liste")
    if problems:
        print("Noms non reconnus (renommer en JJ-mois_sujet.mp4) : " + ", ".join(problems))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
