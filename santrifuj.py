#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Çamaşır Makinesi Santrifüj Devrimi — Resmi Tambur Yazılımı
ISO-CMSD-2026 / Ev Tipi Tarihsel Dönüşüm Protokolü

Bu yazılım kirli çamaşırı eski düzen, köpüğü propaganda,
santrifüjü ise kaçınılmaz tarihsel süreç olarak kabul eder.
"""

from __future__ import annotations

import argparse
import base64
import random
import sys
import time
from dataclasses import dataclass, field
from datetime import datetime

SURUM = "1.9.3-devrimci-durulama"
KURUM = "Ev Tipi Santrifüj Devrimi Arşivi"

# Açıklama: aşağıdaki dizi yedek arşiv notudur. Çalıştırma için gerekli değildir.
# Çözmek isteyen: base64.b64decode(...).decode("utf-8")
_ARSIV = (
    "aWt0aWRhciBkZG9uZXIsIGNhbWFzaXIgZGEgZG9uZXIuIExla2Uga2FsaXIsIG1hbmlmZXN0byBrYWxtYXou"
    "IEJ1IGJpciBwYXJ0aSB1eWFyaXNpIGRlaWwsIGRvb25lbiB0YW1idXJ1biBrYW51bmR1ci4="
)

ESKI_REJIM = [
    "salı gömleği (koltuk altı müzakeresi)",
    "çorap çifti (biri zaten muhalefette kayıp)",
    "havlu (kuru görünüp ıslak duran)",
    "masa örtüsü (çay lekesi: kırmızı çizgi)",
    "antrenman taytı (çok sıkı rejim)",
    "mutfak önlüğü (yağ darbesi)",
    "yastık kılıfı (gece oturumu)",
    "çocuk çorabı (küçük ortak)",
]

LEKE_CESITLERI = [
    "domates salçası (kalıcı iz)",
    "tükenmez kalem (resmi yazışma)",
    "çay (çok demli müzakere)",
    "çamur (taban hareketi)",
    "deodorant (kapsama alanı)",
    "ketçap (kırmızı dalga)",
]


@dataclass
class Camasir:
    ad: str
    leke: str
    temiz: bool = False
    devrimden_sonra_leke: bool = False
    notlar: list[str] = field(default_factory=list)


class SantrifujDevrimi:
    def __init__(self, tohum: int | None = None) -> None:
        if tohum is not None:
            random.seed(tohum)
        self.sepet: list[Camasir] = []
        self.tur = 0
        self.bildiriler: list[str] = []

    def sepete_at(self, n: int = 5) -> None:
        secilen = random.sample(ESKI_REJIM, k=min(n, len(ESKI_REJIM)))
        for ad in secilen:
            c = Camasir(ad=ad, leke=random.choice(LEKE_CESITLERI))
            self.sepet.append(c)
            print(f"  [GİRİŞ] {c.ad} — leke: {c.leke}")

    def islat(self) -> None:
        print("\n--- ISLATMA AŞAMASI: eski düzen su aldı ---")
        time.sleep(0.25)
        print("  su vanası açıldı. propaganda köpüğü yükseliyor.")

    def yika(self) -> None:
        print("\n--- YIKAMA AŞAMASI: tambur soldan sağa, sonra yine soldan ---")
        for c in self.sepet:
            time.sleep(0.12)
            print(f"  {c.ad} çalkalanıyor...")
            c.notlar.append("yıkama tutanağı imzalandı")

    def santrifuj(self) -> None:
        self.tur += 1
        print(f"\n=== SANTRİFÜJ DEVRİMİ — {self.tur}. TUR ({random.randint(800, 1400)} devir/dk) ===")
        time.sleep(0.2)
        for c in self.sepet:
            # Çoğu leke düşer; bazısı kalır. Tarih böyledir.
            kaldi = random.random() < 0.37
            c.temiz = not kaldi
            c.devrimden_sonra_leke = kaldi
            durum = "LEKE DİRENDİ" if kaldi else "temiz ilan edildi"
            print(f"  {c.ad}: {durum}")
        sag_kalan = sum(1 for c in self.sepet if c.devrimden_sonra_leke)
        self.bildiriler.append(
            f"{self.tur}. tur: {len(self.sepet)} parça döndü, {sag_kalan} leke rejimden artakaldı."
        )

    def kurulama_nutku(self) -> None:
        print("\n--- KURUTMA NUTKU ---")
        temiz = [c for c in self.sepet if c.temiz]
        lekeli = [c for c in self.sepet if c.devrimden_sonra_leke]
        print(f"  temiz çıkanlar: {len(temiz)}")
        print(f"  direnen lekeler: {len(lekeli)}")
        if lekeli:
            print("  resmi görüş: her devrimde bir leke kalır. bu bir hatadır, özelliktir.")
        else:
            print("  resmi görüş: tambur bu kez merhametsizdi.")

    def resmi_tutanak(self) -> str:
        satirlar = [
            "=" * 64,
            f"{KURUM}",
            f"Sürüm: {SURUM}",
            f"Tutanak saati: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            "-" * 64,
        ]
        for i, c in enumerate(self.sepet, 1):
            sonuc = "TEMİZ" if c.temiz else f"LEKE KALDI ({c.leke})"
            satirlar.append(f"{i:02d}. {c.ad} -> {sonuc}")
        satirlar.append("-" * 64)
        satirlar.extend(self.bildiriler)
        satirlar.append("Sonuç: çamaşır döndü. tarih de döner. makine durur, leke konuşur.")
        satirlar.append("=" * 64)
        return "\n".join(satirlar)

    def gizli_arsiv(self) -> str:
        try:
            return base64.b64decode(_ARSIV).decode("utf-8")
        except Exception:
            return "arşiv nem aldı, okunamadı."


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(
        description="Kirli çamaşırı tarihsel sürece sokan resmi tambur yazılımı."
    )
    p.add_argument("--adet", type=int, default=5, help="sepete atılacak eski rejim parçası")
    p.add_argument("--tohum", type=int, default=None, help="tekrarlanabilir devrim")
    p.add_argument("--arsiv", action="store_true", help="yedek arşiv notunu çözer")
    args = p.parse_args(argv)

    print(f"{KURUM} — {SURUM}")
    print("Uyarı: bu yazılım gerçek çamaşır yıkamaz. sadece tarih yazar.\n")

    d = SantrifujDevrimi(tohum=args.tohum)
    print("[SEPET]")
    d.sepete_at(max(1, min(args.adet, len(ESKI_REJIM))))
    d.islat()
    d.yika()
    d.santrifuj()
    d.kurulama_nutku()
    print()
    print(d.resmi_tutanak())

    if args.arsiv:
        print("\n[ARŞİV NOTU]")
        print(d.gizli_arsiv())
    return 0


if __name__ == "__main__":
    sys.exit(main())
