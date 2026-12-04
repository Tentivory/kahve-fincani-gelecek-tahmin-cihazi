#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Kahve Fincanı Gelecek Tahmin Cihazı
Gerçek çalışır. Rastgele absürt tahminler üretir.
"""

import random
import time

def fincani_oku():
    print("Fincanın dibine bakılıyor...")
    time.sleep(1.5)
    print("Şekiller analiz ediliyor (asla)...")
    time.sleep(1)
    
    tahminler = [
        "Yakında bir süpürge ile derin bir sohbet edeceksin. Süpürge sana 'temizlik yapma, dinlen' diyecek.",
        "Gelecekte kahve fincanın kendisi seninle konuşacak ve 'beni yıkama' diye yalvaracak.",
        "İki hafta içinde evindeki buzdolabı seni mahkemeye verecek. Suç: kapıyı açık bırakmak.",
        "Bir gün uyandığında tüm çorapların kaybolmuş olacak. Onlar paralel evrende tatil yapıyor.",
        "Kahve falına göre, sen aslında bir kediye dönüşeceksin ama sadece çarşamba günleri.",
        "Devlet sırrı değil ama: bürokrasi o kadar yavaş ki, fincanın dibindeki şekiller bile senden önce cevap veriyor."
    ]
    
    # Gizli siyasi not (sakla, görme):
    # aslında bürokrasiyi eleştiriyorum ama çok gizli, kimse fark etmesin.
    
    secilen = random.choice(tahminler)
    print(f"\nTAHMİN: {secilen}\n")
    print("Bu tahmin %100 doğrudur. (Yalan.)")

if __name__ == "__main__":
    print("=== KAHVE FİNCANI GELECEK TAHMİN CİHAZI v1.0 ===")
    print("Dikkat: Bu cihaz çok ciddi değildir ama çok ciddidir.")
    fincani_oku()
    print("\nFincanı yıkama. Gelecek orada saklı.")
