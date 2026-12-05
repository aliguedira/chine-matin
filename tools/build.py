#!/usr/bin/env python3
"""Construit le podcast « Le point Chine du matin ».

Usage :
    python3 tools/build.py episodes/AAAA-MM-JJ.md   # produit l'audio de cet épisode
    python3 tools/build.py --feed                    # régénère feed.xml et index.html

Chaque épisode est un fichier Markdown avec un en-tête YAML (date, title, sources)
suivi du texte lu à l'antenne. L'audio est produit avec Piper (voix française
hors ligne) puis encodé en MP3 avec ffmpeg.
"""
import email.utils
import html
import json
import os
import re
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE_URL = "https://aliguedira.github.io/chine-matin"
VOICE_URL = "https://huggingface.co/rhasspy/piper-voices/resolve/main/fr/fr_FR/siwis/medium/fr_FR-siwis-medium.onnx"
VOICE_DIR = Path(os.environ.get("VOICE_DIR", "/tmp/piper-voice"))
KEEP = 30  # nombre d'épisodes conservés dans le flux
# Identifiant du podcast (UUIDv5 du flux, norme Podcast Index) et préfixe de mesure OP3
PODCAST_GUID = "51d7a232-4526-548a-9ae2-3ccd9040a090"
OP3 = f"https://op3.dev/e,pg={PODCAST_GUID}/"
STATS_URL = f"https://op3.dev/show/{PODCAST_GUID}"

TITLE = "Le point Chine du matin"
DESCRIPTION = ("Trois minutes chaque matin pour comprendre la Chine de l'intérieur : "
               "les grands sujets, les acteurs de la décision, le calendrier politique et "
               "les débats du moment, d'après la presse de Chine continentale et de Hong Kong. "
               "Synthèse générée automatiquement par Claude.")


def parse(md_path: Path):
    raw = md_path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", raw, re.S)
    if not m:
        sys.exit(f"En-tête manquant dans {md_path}")
    head, body = m.groups()
    meta = {"sources": []}
    for line in head.splitlines():
        if line.startswith("  - "):
            meta["sources"].append(line[4:].strip())
        elif ":" in line:
            k, v = line.split(":", 1)
            if k.strip() == "sources":
                continue
            meta[k.strip()] = v.strip().strip('"')
    return meta, body.strip()


def tts_text(body: str) -> str:
    prons = json.loads((ROOT / "tools" / "pronunciations.json").read_text(encoding="utf-8"))
    text = body
    for k in sorted(prons, key=len, reverse=True):
        text = text.replace(k, prons[k])
    text = text.replace("« ", "").replace(" »", "").replace("«", "").replace("»", "")
    return text


def ensure_voice():
    VOICE_DIR.mkdir(parents=True, exist_ok=True)
    onnx = VOICE_DIR / "fr.onnx"
    if not onnx.exists() or onnx.stat().st_size < 1_000_000:
        subprocess.run(["curl", "-sSL", "-o", str(onnx), VOICE_URL], check=True)
        subprocess.run(["curl", "-sSL", "-o", str(onnx) + ".json", VOICE_URL + ".json"], check=True)
    return onnx


def make_audio(md_path: Path):
    meta, body = parse(md_path)
    onnx = ensure_voice()
    out = ROOT / "audio" / f"{md_path.stem}.mp3"
    out.parent.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as td:
        wav = Path(td) / "ep.wav"
        subprocess.run(["piper", "-m", str(onnx), "-f", str(wav), "--sentence_silence", "0.35"],
                       input=tts_text(body).encode("utf-8"), check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(wav),
                        "-af", "loudnorm=I=-16:TP=-1.5", "-ac", "1", "-ar", "24000",
                        "-codec:a", "libmp3lame", "-b:a", "64k",
                        "-metadata", f"title={meta['title']}", "-metadata", f"artist={TITLE}",
                        str(out)], check=True)
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                         "-of", "csv=p=0", str(out)]).decode().strip())
    print(f"{out.name} : {dur:.0f} s, {len(body.split())} mots")
    return out, dur


def build_feed():
    eps = sorted((ROOT / "episodes").glob("*.md"), reverse=True)
    # purge des épisodes trop anciens
    for old in eps[KEEP:]:
        old.unlink()
        mp3 = ROOT / "audio" / f"{old.stem}.mp3"
        if mp3.exists():
            mp3.unlink()
    eps = eps[:KEEP]
    items, rows = [], []
    for md in eps:
        meta, body = parse(md)
        mp3 = ROOT / "audio" / f"{md.stem}.mp3"
        if not mp3.exists():
            continue
        dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                             "-of", "csv=p=0", str(mp3)]).decode().strip())
        hh, mm = (meta.get("time") or "06:50").split(":")
        pub = datetime.fromisoformat(meta["date"]).replace(hour=int(hh), minute=int(mm), tzinfo=timezone.utc)
        url = OP3 + f"{BASE_URL}/audio/{mp3.name}".removeprefix("https://")
        notes = "<p>" + "</p><p>".join(html.escape(p) for p in body.split("\n\n")) + "</p>"
        if meta["sources"]:
            notes += "<p><b>Sources</b></p><ul>" + "".join(
                f"<li>{html.escape(s)}</li>" for s in meta["sources"]) + "</ul>"
        title = f"{meta['date']} · {meta['title']}"
        items.append(f"""    <item>
      <title>{html.escape(title)}</title>
      <guid isPermaLink="false">chine-matin-{md.stem}</guid>
      <pubDate>{email.utils.format_datetime(pub)}</pubDate>
      <enclosure url="{url}" length="{mp3.stat().st_size}" type="audio/mpeg"/>
      <itunes:duration>{int(dur)}</itunes:duration>
      <description><![CDATA[{notes}]]></description>
    </item>""")
        rows.append(f'<li><b>{html.escape(meta["date"])}</b> — {html.escape(meta["title"])} '
                    f'<audio controls preload="none" src="{url}"></audio></li>')
    now = email.utils.format_datetime(datetime.now(timezone.utc))
    feed = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd" xmlns:atom="http://www.w3.org/2005/Atom" xmlns:podcast="https://podcastindex.org/namespace/1.0">
  <channel>
    <title>{TITLE}</title>
    <link>{BASE_URL}/</link>
    <atom:link href="{BASE_URL}/feed.xml" rel="self" type="application/rss+xml"/>
    <podcast:guid>{PODCAST_GUID}</podcast:guid>
    <language>fr</language>
    <description>{html.escape(DESCRIPTION)}</description>
    <itunes:summary>{html.escape(DESCRIPTION)}</itunes:summary>
    <itunes:author>Le point Chine du matin</itunes:author>
    <itunes:image href="{BASE_URL}/cover.png"/>
    <itunes:category text="News"/>
    <itunes:explicit>false</itunes:explicit>
    <itunes:block>Yes</itunes:block>
    <lastBuildDate>{now}</lastBuildDate>
{chr(10).join(items)}
  </channel>
</rss>
"""
    (ROOT / "feed.xml").write_text(feed, encoding="utf-8")
    (ROOT / "index.html").write_text(f"""<!DOCTYPE html><html lang="fr"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>{TITLE}</title><body style="font-family:system-ui;max-width:640px;margin:2em auto;padding:0 1em">
<h1>{TITLE}</h1><p>{html.escape(DESCRIPTION)}</p>
<p><a href="podcast://{BASE_URL[8:]}/feed.xml" style="display:inline-block;background:#A61B1B;color:#fff;padding:.7em 1.2em;border-radius:8px;text-decoration:none;font-weight:600">S'abonner sur iPhone (Apple Podcasts)</a></p><p>Autres applis (Podcast Addict, Overcast, Pocket Casts…) : ajouter ce flux par URL<br><code>{BASE_URL}/feed.xml</code></p>
<ul style="line-height:2.4">{''.join(rows)}</ul></body></html>
""", encoding="utf-8")
    print(f"feed.xml : {len(items)} épisode(s)")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--feed":
        build_feed()
    elif len(sys.argv) > 1:
        make_audio(Path(sys.argv[1]))
    else:
        sys.exit(__doc__)
