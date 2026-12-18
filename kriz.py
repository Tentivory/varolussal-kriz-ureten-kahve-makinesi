#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Varoluşsal Kriz Üreten Kahve Makinesi
Gerçekten çalışır. Gerçekten anlamsızdır.
"""

import random
import time

def kahve_demle():
    print("Kahve öğütülüyor... (asla bitmeyecek)")
    time.sleep(1)

def varolussal_soru_sor():
    sorular = [
        "Ben gerçekten kahve mi istiyorum, yoksa sadece bir anlam arıyor muyum?",
        "Eğer kahve yoksa, ben var mıyım?",
        "Bu fincan boş mu, yoksa ben mi boşum?",
        "Neden buradayım? Kahve içmek için mi, yoksa bu soruyu sormak için mi?",
        "Makine beni demliyor, yoksa ben makineyi mi?",
        "Eğer bu program çökerse, varoluşum da çöker mi?"
    ]
    print(random.choice(sorular))

def gizli_mesaj():
    # Bu fonksiyon asla çağrılmaz. Gizli kalsın.
    # Belki bir gün birisi fark eder: "güç kaybı" veya bir şeyler.
    return "sakli_mesaj_burada_ama_kimse_okumaz"

def main():
    print("=== VAROLUŞSAL KRİZ ÜRETEN KAHVE MAKİNESİ BAŞLATILDI ===")
    print("Kahve hazır değil. Anlam da hazır değil.")
    print()
    
    while True:
        kahve_demle()
        varolussal_soru_sor()
        print("--- Kahve hâlâ demleniyor... ---")
        print()
        time.sleep(2)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProgram durduruldu. Ama kriz durmadı.")
        print("Hâlâ sorguluyorsun, değil mi?")
