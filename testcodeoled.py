import oled
import time

def test_et():
    # --- 1. YAZ & TEMIZLE TESTI (Farkli boyutlar ve ust uste yazma) ---
    oled.yaz("TEST 1: YAZ", boyut=1, x=0, y=0)
    oled.yaz("Boyut 2", boyut=2, x=0, y=14, temizle_once=False)
    oled.yaz("Boyut 3", boyut=3, x=0, y=36, temizle_once=False)
    time.sleep(2.5)
    
    oled.temizle()
    time.sleep(0.5)

    # --- 2. CIZGI TESTI (String aralik, tuple ve tek deger kullanimi) ---
    oled.yaz("TEST 2: CIZGI", boyut=1, x=20, y=0)
    # Yatay ince cizgi (y=12, x=0'dan 127'ye)
    oled.cizgi(12, "0-127")
    # Kalin yatay cizgi (y=20 ile 25 arasi, x=10 ile 110 arasi)
    oled.cizgi("20-25", (10, 110))
    # Dikey cizgiler (sol ve sag kenar)
    oled.cizgi("30-60", "5-8")
    oled.cizgi("30-60", "119-122")
    # Ortaya kare/blok cizgi
    oled.cizgi("35-55", 50, 75)
    time.sleep(2.5)

    # --- 3. BUYUK ORTA HARF TESTI ---
    oled.yaz("TEST 3: BUYUK HARF", boyut=1, x=5, y=28)
    time.sleep(1.2)
    for harf in ["A", "B", "1", "!"]:
        oled.buyukortaharf(harf)
        time.sleep(0.7)

    # --- 4. KAYAYAZ TESTI (Normal ve Buyuk Boyut) ---
    oled.kayayaz("TEST 4: Kayayaz Boyut 1...", kaymahizi=0.01, boyut=1, y=28)
    oled.kayayaz("BUYUK KAYAN YAZI", kaymahizi=0.01, boyut=2, y=24)

    # --- 5. ICUBUK (ILERLEME CUBUGU) TESTI ---
    # 5a: Varsayilan ortalanmis cubuk (2 saniyede dolar)
    oled.yaz("TEST 5: ICUBUK (2sn)", boyut=1, x=5, y=5)
    oled.icubuk(10, 117, hiz=2, kalinlik=12, temizle_once=False)
    time.sleep(0.8)

    # 5b: Ust uste iki farkli cubuk ve aninda dolma (hiz=0) testi
    oled.yaz("Coklu & Hizli Cubuk", boyut=1, x=5, y=2)
    oled.icubuk(5, 122, hiz=1.5, kalinlik=8, y=18, temizle_once=False)
    oled.icubuk(122, 5, hiz=0, kalinlik=8, y=35, temizle_once=False) # Ters x ve hiz=0 testi
    time.sleep(1.5)

    # --- BITIS ---
    oled.yaz("TUM TESTLER", boyut=2, x=0, y=12)
    oled.yaz("TAMAMLANDI", boyut=2, x=4, y=36, temizle_once=False)
    time.sleep(2)
    oled.temizle()

if __name__ == "__main__":
    test_et()
