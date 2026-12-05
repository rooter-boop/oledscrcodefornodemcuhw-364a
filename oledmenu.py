
from machine import Pin, SoftI2C
import ssd1306
import time
import oled

_i2c = SoftI2C(scl=Pin(12), sda=Pin(14))
ekran = ssd1306.SSD1306_I2C(128, 64, _i2c)

buton = Pin(0, Pin.IN, Pin.PULL_UP)

ESIK = 150


def tus_oku():
    while buton.value() == 1:
        time.sleep_ms(2)

    time.sleep_ms(25)

    if buton.value() == 1:
        return None

    baslangic = time.ticks_ms()
    secildi = False

    while buton.value() == 0:
        sure = time.ticks_diff(time.ticks_ms(), baslangic)

        doluluk = min(128, sure * 128 // ESIK)

        ekran.fill_rect(0, 60, 128, 4, 0)

        if doluluk > 0:
            ekran.fill_rect(0, 60, doluluk, 4, 1)

        ekran.show()

        if sure > ESIK:
            secildi = True

        time.sleep_ms(3)

    time.sleep_ms(25)

    ekran.fill_rect(0, 60, 128, 4, 0)
    ekran.show()

    return secildi


def ciz(liste, secili):
    ekran.fill(0)

    baslangic = (secili // 5) * 5

    for i in range(baslangic, min(baslangic + 5, len(liste))):
        y = (i - baslangic) * 11

        if i == secili:
            ekran.text(">", 0, y)

        ekran.text(str(liste[i])[:19], 12, y)

    ekran.show()


def alt_menu(parent, kwargs):
    altlar = []
    kodlar = []

    n = 1

    while True:
        ek = "" if n == 1 else str(n)

        ad = kwargs.get(parent + "subbutton" + ek)

        if ad is None:
            break

        altlar.append(str(ad).strip())

        kodlar.append(
            kwargs.get(parent + "subbuttonkodu" + ek)
        )

        n += 1

    if not altlar:
        return

    secili = 0

    while True:
        ciz(altlar, secili)

        uzun = tus_oku()

        if uzun is None:
            continue

        if not uzun:
            secili = (secili + 1) % len(altlar)
            continue

        kod = kodlar[secili]

        if kod:
            try:
                exec(kod, globals())

            except Exception as hata:
                ekran.fill(0)
                ekran.text("KOD HATASI", 0, 0)
                ekran.text(str(hata)[:20], 0, 16)
                ekran.show()

            time.sleep(2)

        return


def menu(secler, **kwargs):
    ana = [
        x.strip()
        for x in secler.split(",")
        if x.strip()
    ]

    if "progctrl" not in ana:
        ana.append("progctrl")

    secili = 0

    while True:
        ciz(ana, secili)

        uzun = tus_oku()

        if uzun is None:
            continue

        if not uzun:
            secili = (secili + 1) % len(ana)
            continue

        parent = ana[secili]

        if parent == "progctrl":
            while True:
                ciz(["CIK(PROG)"], 0)

                cik = tus_oku()

                if cik is True:
                    ekran.fill(0)
                    ekran.show()
                    return

        else:
            alt_menu(parent, kwargs)

