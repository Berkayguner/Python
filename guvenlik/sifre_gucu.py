"""Parolanın uzunluğuna ve karakter çeşitliliğine göre puan verir (en fazla 8)."""
import string
from getpass import getpass
from pathlib import Path

YAYGIN_DOSYASI = Path(__file__).with_name("common.txt")


def puanla(parola, yaygin=()):
    if parola in yaygin:
        return 0
    uzunluk_puani = sum(len(parola) >= sinir for sinir in (8, 12, 17, 20))
    gruplar = (string.ascii_uppercase, string.ascii_lowercase, string.digits, string.punctuation)
    cesit_puani = sum(any(c in grup for c in parola) for grup in gruplar)
    return uzunluk_puani + cesit_puani


if __name__ == "__main__":
    yaygin = set()
    if YAYGIN_DOSYASI.exists():
        yaygin = set(YAYGIN_DOSYASI.read_text(encoding="utf-8").splitlines())
    puan = puanla(getpass("Parolanız: "), yaygin)
    seviye = "zayıf" if puan < 4 else "orta" if puan < 6 else "güçlü"
    print(f"Parola {seviye}. Puan: {puan} / 8")
