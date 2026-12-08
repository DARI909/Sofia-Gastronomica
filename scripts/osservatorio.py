"""Compone il bollettino da schede redazionali e verifica le fonti prima del deploy."""
import argparse
import json
from datetime import datetime
from pathlib import Path
from urllib.parse import urlparse
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
SOURCES = (
    {
        "title": "Da granello a patrimonio",
        "text": "Il couscous comincia in campo con la coltivazione del cereale. L’UNESCO descrive come macinazione, lavorazione manuale e cottura al vapore si intrecciano con i gesti della condivisione.",
        "publisher": "UNESCO",
        "url": "https://ich.unesco.org/en/RL/knowledge-know-how-and-practices-pertaining-to-the-production-and-consumption-of-couscous-01602",
        "marker": "couscous",
    },
    {
        "title": "L’acqua lascia la pentola",
        "text": "L’evaporazione trasforma l’acqua liquida in vapore. Lo stesso passaggio descrive un processo del ciclo idrologico e una parte di ciò che accade quando si concentra una salsa.",
        "publisher": "USGS",
        "url": "https://www.usgs.gov/water-science-school/science/evaporation-and-water-cycle",
        "marker": "evaporation",
    },
    {
        "title": "I gesti che diventano patrimonio",
        "text": "L’UNESCO mette al centro le pratiche che si tramandano, come la preparazione e la condivisione del cibo. Un piatto si può studiare anche attraverso chi insegna i gesti, quando li compie e con chi mangia.",
        "publisher": "UNESCO",
        "url": "https://www.unesco.org/en/articles/food-and-intangible-heritage-flavourful-relationship",
        "marker": "intangible heritage",
    },
)


def main():
    args = argparse.ArgumentParser()
    args.add_argument("--seed", action="store_true", help="Usa le schede verificate in redazione per il primo archivio")
    options = args.parse_args()
    target = ROOT / "osservatorio.json"
    today = datetime.now(ZoneInfo("Europe/Rome")).date()
    archive = json.loads(target.read_text()) if target.exists() else []
    if any(entry["date"] == today.isoformat() for entry in archive):
        return
    published = {entry["url"] for entry in archive}
    source = next((entry for entry in SOURCES if entry["url"] not in published), None)
    if source is None:
        print("Archivio delle schede esaurito. Aggiungere nuove fonti redazionali.")
        return
    if not options.seed:
        request = Request(source["url"], headers={"User-Agent": "SofiaGastronomica/1.0"})
        with urlopen(request, timeout=30) as response:
            if urlparse(response.url).hostname != urlparse(source["url"]).hostname:
                raise ValueError("Il dominio della fonte è cambiato")
            if source["marker"] not in response.read(2_000_000).decode("utf-8", errors="replace").lower():
                raise ValueError("Riferimento editoriale assente nella fonte")
    bulletin = {key: value for key, value in source.items() if key != "marker"}
    archive.insert(0, {"date": today.isoformat(), **bulletin})
    target.write_text(json.dumps(archive, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    main()
