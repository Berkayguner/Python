"""Bir klasördeki dosyaları türlerine göre alt klasörlere ayırır.

Kullanım:
    python dosya_duzenleyici.py KLASOR            # sadece ne yapacağını gösterir
    python dosya_duzenleyici.py KLASOR --uygula   # dosyaları taşır
"""
import argparse
import shutil
from pathlib import Path

TURLER = {
    "Resimler": {".jpg", ".jpeg", ".png", ".gif", ".webp"},
    "Belgeler": {".pdf", ".docx", ".txt", ".xlsx", ".pptx"},
    "Videolar": {".mp4", ".mkv", ".mov"},
    "Muzik": {".mp3", ".wav"},
    "Arsivler": {".zip", ".rar", ".7z"},
}


def hedef_klasor(dosya):
    for ad, uzantilar in TURLER.items():
        if dosya.suffix.lower() in uzantilar:
            return ad
    return "Diger"


def duzenle(klasor, uygula=False):
    for dosya in sorted(klasor.iterdir()):
        if not dosya.is_file() or dosya.name.startswith("."):
            continue
        hedef = klasor / hedef_klasor(dosya) / dosya.name
        if hedef.exists():
            print(f"Atlandı (zaten var): {dosya.name}")
            continue
        print(f"{dosya.name} -> {hedef.parent.name}/")
        if uygula:
            hedef.parent.mkdir(exist_ok=True)
            shutil.move(dosya, hedef)


if __name__ == "__main__":
    ayristirici = argparse.ArgumentParser(description="Dosyaları türlerine göre ayırır.")
    ayristirici.add_argument("klasor", type=Path)
    ayristirici.add_argument("--uygula", action="store_true")
    a = ayristirici.parse_args()
    if not a.klasor.is_dir():
        ayristirici.error("Klasör bulunamadı.")
    duzenle(a.klasor, a.uygula)
