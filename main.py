import requests
from bs4 import BeautifulSoup as bs
import csv
from urllib.parse import urljoin
import sys
from pathlib import Path

# L'url de base du site books to scrape
BASE_URL = "https://books.toscrape.com/"
ROOT_DIR = Path(__file__).resolve().parent.parent #racine du projet
OUT_DIR = ROOT_DIR / "output"
CSV_DIR = OUT_DIR / "csv"
IMG_DIR = OUT_DIR / "images"

# crée les dossiers s'ils n'existent pas
CSV_DIR.mkdir(parents=True, exist_ok=True)
IMG_DIR.mkdir(parents=True, exist_ok=True)

if __name__ == "__main__":
    main()