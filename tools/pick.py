#!/usr/bin/env python3
"""Tire au hasard la province du jour et propose le portrait du jour.

Usage : python3 tools/pick.py
Exclut les provinces et les personnalités déjà traitées dans les épisodes
présents dans episodes/ (champs `province:` et `portrait:` de l'en-tête).
"""
import random
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

PROVINCES = [
    "Pékin", "Tianjin", "Shanghai", "Chongqing", "Hebei", "Shanxi", "Liaoning", "Jilin",
    "Heilongjiang", "Jiangsu", "Zhejiang", "Anhui", "Fujian", "Jiangxi", "Shandong", "Henan",
    "Hubei", "Hunan", "Guangdong", "Hainan", "Sichuan", "Guizhou", "Yunnan", "Shaanxi",
    "Gansu", "Qinghai", "Mongolie-Intérieure", "Guangxi", "Tibet", "Ningxia", "Xinjiang",
    "Hong Kong", "Macao",
]

# Bureau politique élu en 2022 (20e Comité central). Comité permanent en premier.
# Avant chaque portrait, vérifier la situation actuelle de la personne
# (fonction, enquête éventuelle) dans une source du jour.
BUREAU_POLITIQUE = [
    "Li Qiang", "Zhao Leji", "Wang Huning", "Cai Qi", "Ding Xuexiang", "Li Xi",
    "Wang Yi", "Yin Li", "Shi Taifeng", "Li Ganjie", "Li Shulei", "Li Hongzhong",
    "He Lifeng", "Zhang Guoqing", "Chen Wenqing", "Chen Min'er", "Yuan Jiajun",
    "Huang Kunming", "Zhang Youxia", "Ma Xingrui", "Chen Jining", "He Weidong",
]


def used(field):
    seen = []
    for md in sorted((ROOT / "episodes").glob("*.md"), reverse=True):
        m = re.search(rf"^{field}:\s*(.+)$", md.read_text(encoding="utf-8"), re.M)
        if m:
            seen.append(m.group(1).strip())
    return seen


if __name__ == "__main__":
    done_p = used("province")
    left = [p for p in PROVINCES if p not in done_p] or PROVINCES
    print("Province du jour :", random.choice(left))
    done_b = used("portrait")
    left_b = [b for b in BUREAU_POLITIQUE if b not in done_b] or BUREAU_POLITIQUE
    print("Portraits restants (dans l'ordre) :", ", ".join(left_b))
