#!/usr/bin/env python3
"""Veille des newsletters d'analystes sur la Chine.

Usage : python3 tools/veille.py [heures]   (par défaut 72)
Affiche les articles publiés pendant la période, avec auteur, date, lien
et début du texte. Lire ensuite l'article choisi avec WebFetch.
"""
import html
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime

# (nom, flux, présentation à reprendre à l'antenne pour situer l'auteur)
SOURCES = [
    ("Pekingnology", "https://www.pekingnology.com/feed",
     "Zichen Wang, chercheur au Center for China and Globalization, un think tank non gouvernemental de Pékin, ancien journaliste de Xinhua"),
    ("The East is Read", "https://www.eastisread.com/feed",
     "Zichen Wang et Yuxuan Jia, du Center for China and Globalization à Pékin, qui traduisent des textes de la presse et des intellectuels chinois"),
    ("Sinification", "https://www.sinification.org/feed",
     "Thomas des Garets Geddes, qui traduit et analyse les débats des intellectuels de l'establishment chinois"),
    ("Beijing Baselines", "https://beijingbaselines.substack.com/feed",
     "une lettre qui traduit des textes de tout l'éventail de la pensée chinoise"),
    ("Tracking People's Daily", "https://trackingpeoplesdaily.substack.com/feed",
     "Manoj Kewalramani, chercheur indien à l'institut Takshashila, qui dépouille chaque jour le Quotidien du Peuple"),
    ("Baiguan", "https://www.baiguan.news/feed",
     "Robert Wu et Amber Zhang, qui analysent l'économie chinoise à partir de données"),
    ("High Capacity", "https://www.highcapacity.org/feed",
     "Kyle Chan, chercheur spécialiste de la politique industrielle chinoise"),
    ("Ginger River Review", "https://www.gingerriver.com/feed",
     "Jiang Jiang, qui traduit et commente la presse officielle chinoise ; sa lettre est liée à des médias d'État"),
    ("ChinAI", "https://chinai.substack.com/feed",
     "Jeffrey Ding, professeur à l'université George Washington, qui traduit des textes chinois sur l'intelligence artificielle"),
    ("Interconnected", "https://interconnect.substack.com/feed",
     "Kevin Xu, investisseur et ancien conseiller à la Maison-Blanche, sur la technologie chinoise"),
    ("Discourse Power", "https://discoursepower.substack.com/feed",
     "Tuvia Gering, chercheur israélien qui étudie le discours stratégique chinois"),
    ("The China-MENA Newsletter", "https://chinamena.substack.com/feed",
     "Jonathan Fulton, chercheur spécialiste des relations entre la Chine, le Moyen-Orient et l'Afrique du Nord"),
    ("ChinaTalk", "https://www.chinatalk.media/feed",
     "Jordan Schneider, sur la technologie et les relations sino-américaines"),
    ("Sinocism", "https://sinocism.com/feed",
     "Bill Bishop, observateur américain de la politique chinoise ; une partie des articles est payante"),
]


def clean(t, n=400):
    t = html.unescape(re.sub(r"<[^>]+>", " ", t or ""))
    return re.sub(r"\s+", " ", t).strip()[:n]


def main():
    hours = int(sys.argv[1]) if len(sys.argv) > 1 else 72
    since = datetime.now(timezone.utc) - timedelta(hours=hours)
    for name, url, who in SOURCES:
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 chine-matin"})
            root = ET.fromstring(urllib.request.urlopen(req, timeout=20).read())
        except Exception as e:  # une source en panne ne bloque pas les autres
            print(f"## {name} : indisponible ({e.__class__.__name__})\n")
            continue
        items = []
        for it in root.iter("item"):
            try:
                d = parsedate_to_datetime(it.findtext("pubDate"))
            except Exception:
                continue
            if d >= since:
                items.append((d, it))
        if not items:
            continue
        print(f"## {name} — {who}")
        for d, it in sorted(items, key=lambda x: x[0], reverse=True):
            print(f"- {d:%Y-%m-%d} | {clean(it.findtext('title'), 200)}")
            print(f"  {it.findtext('link')}")
            print(f"  {clean(it.findtext('description'))}")
        print()


if __name__ == "__main__":
    main()
