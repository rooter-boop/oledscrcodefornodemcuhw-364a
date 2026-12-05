
import oled
import oledmenu

oled.temizle()

oledmenu.menu(
    secler="secenek1, secenek2, secenek3",

    secenek1subbutton="TEST 1",
    secenek1subbuttonkodu='oled.yaz("TEST 1 OK", 1)',

    secenek1subbutton2="TEST 2",
    secenek1subbuttonkodu2='oled.yaz("TEST 2 OK", 1)',

    secenek2subbutton="YAZI TESTI",
    secenek2subbuttonkodu='oled.yaz("YAZI TESTI", 1)',

    secenek2subbutton2="TEMIZLE",
    secenek2subbuttonkodu2='oled.temizle()',

    secenek3subbutton="CIzgI TESTI",
    secenek3subbuttonkodu='oled.icubuk(1, 64, 10, 10)'
)
