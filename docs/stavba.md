[← Beatnik](../README.md) · [Tisk](../EasyPrint/README.md) · [Firmware](../firmware/README.md)

# Stavba od prvního drátku po zadní víko

Začni elektronikou položenou na nevodivé podložce. Když se oči zobrazí správně ještě před montáží, při pozdější závadě už budeš vědět, zda hledat problém v programu, nebo třeba ve stlačeném vodiči.

## Co si připravit

| Počet | Součást | Co zkontrolovat |
|---:|---|---|
| 1 | ESP32-C3 SuperMini, 4 MB, USB-C | Model počítá s deskou 18 × 23 mm a mezerou mezi lištami 18,7 mm. Nejde o desku s integrovaným displejem. |
| 1 | GC9A01, IPS 1,28″, SPI, 240 × 240 | Sedm vývodů, bez samostatného BL. U jiné verze ověř pinout a podsvícení podle dokumentace modulu. |
| 7 | Krátké ohebné vodiče | Raději pájet přímo než přidat vysokou kolíkovou lištu. Nech rezervu pro odklopení víka. |
| 1 | Datový kabel USB-C | Kabel jen pro nabíjení nestačí k nahrání programu. Záleží i na tloušťce plastu kolem zástrčky. |
| 4 | Samořezné šrouby do plastu cca 2 × 8 mm | Otvory Ø 1,7 mm. Typ závitu ověř na vzorku, nepoužívej sílu. |
| dle potřeby | PLA, tenká izolační a oboustranná páska, pružné lepidlo | Krémová, grafitová a červená jsou návrh barev. Mechanika nezávisí na barvě. |

Hodí se posuvné měřítko, páječka, multimetr, malý šroubovák a kleštičky na podpěry. Senzor, reproduktor, karta microSD ani baterie nejsou pro Eyes 0.2 potřeba.

## 1. Zapoj sedm signálů

![Barevné schéma GC9A01 a ESP32-C3 SuperMini](zapojeni.png)

> **Před pájením odpoj USB. VCC displeje připoj na 3V3, nikoli na 5 V.** Schéma spojuje názvy signálů, nikoli fyzické pořadí pinů. U různých výrobců může být jiné.

| GC9A01 | SuperMini | Úloha |
|---|---|---|
| VCC | 3V3 | Napájení displeje |
| GND | GND | Společná zem |
| SCL / SCK / CLK | GPIO 4 | Hodiny SPI |
| SDA / MOSI / DIN | GPIO 3 | Data z ESP do displeje |
| RES / RST | GPIO 0 | Reset displeje |
| DC / RS | GPIO 10 | Rozlišení dat a příkazů |
| CS | GPIO 1 | Výběr displeje |

Přestože jsou dvě plošky označené SCL a SDA, tento firmware používá **SPI**, nikoli I²C. Číslování se řídí GPIO v [konfiguraci displeje](../firmware/src/main.cpp). Před zapnutím zkontroluj polaritu a případný zkrat napájení proti zemi.

## 2. Ověř oči bez plastových dílů

1. Pokud je na desce Sauron Eye, nejdřív se rozhodni, jestli potřebuješ zachovat jeho nastavení. Použij volnou desku nebo zálohu. Beatnik původní aplikaci nahradí.
2. [Přelož a nahraj Eyes](../firmware/README.md). Po resetu nedrž BOOT. První výraz jsou přivřené jantarové oči, nikoli logo.
3. Počkej na změnu nálady. Krátkými stisky ověř mimo jiné mrknutí jedním okem a růžová srdíčka. Reset obnoví AUTO.
4. Natoč displej tak, jak bude sedět ve vodítkách, a zkontroluj orientaci. Teprve potom uprav délku vodičů.

<a id="zkouska"></a>
## 3. Zkus malé vzorky místo celé hlavy

![Vodítka v hlavách A a B](heads.png)

| Rozměr desky displeje | Co vytisknout | Jak poznáš, že sedí |
|---|---|---|
| Kulatá Ø 39,5 mm | [test_A.stl](../test_A.stl) | Vejde se do oblouků a vývody směřují do mezery. |
| Obdélníková 36 × 44,5 mm | [test_B.stl](../test_B.stl) | Delší hrana je svisle a sklo je uprostřed otvoru. |
| C3 v obou případech | [test_USB.stl](../test_USB.stl) | S deskou na pásce lze kabel plně zasunout a opět vytáhnout. |

Vzorek hlavy prověří vodítka. **Samotný otvor vzorku má Ø 35,8 mm**, výsledný průhled je Ø 33,2 mm. Pro Easy Print přilož [štít 03](../EasyPrint/STL/03_face.stl), pro Studio 04 [clonu 11](../11_clona.stl). Nic ještě nelep. Zkontroluj, zda není okraj displeje zakrytý nesouměrně a vodiče netlačí na sklo. Při posunutém obrazu neměň měřítko celé figurky, rozhodilo by také otvory šroubů a uchycení C3.

## 4. Sestav Easy Print

![Pět samostatných dílů a složená figurka](../EasyPrint/EasyPrint.png)

Nejdřív [vyber tiskové desky a projdi postup montáže](../EasyPrint/README.md#montáž). Před lepením vyzkoušej následující tři pohyby:

- Sluchátka se nasouvají **zezadu**, ne rozevřením přes čelo. Zadní víko zatím nenasazuj.
- Víko s C3 musí jít vysunout dozadu, aniž by táhlo za pájené spoje. Pohlídej kabely u sloupků šroubů.
- Hlava se spouští **shora** na dva nestejně umístěné kolíky. Jsou vodicí, nikoli zacvakávací.

Na elektroniku používej pouze vhodné izolační materiály. Nelep sklo ani zadní víko. Prostor v těle není nabíječka: nepřipojuj samotnou LiPo přímo na 3V3 ani 5V.

<a id="potize"></a>
## Když se něco nedaří

| Příznak | První kontrola |
|---|---|
| Počítač nevidí port | Zkus datový kabel a přímý USB port. Porovnej `pio device list` před připojením a po něm. |
| Displej je pořád černý | Odpoj napájení. Ověř GND, VCC, reset a zda konkrétní modul nevyžaduje samostatné řízení BL. |
| Podsvícení svítí, obraz chybí | Zkontroluj zvlášť GPIO 3 a 4, pak CS, DC a RES. Ověř, že řadič je skutečně GC9A01. |
| Oči jsou vzhůru nohama | Změň `setRotation(0)` na `setRotation(2)` a nahraj znovu. Pro čtvrtotáčky použij 1 nebo 3. |
| Jantarová je modrá | Porovnej `rgb_order` s dokumentací konkrétního panelu. Neměň současně pořadí barev i inverzi. |
| BOOT zdánlivě nic nedělá | Z AUTO se přepne na Chill. Pokud už Chill vidíš, zkus ještě jeden krátký stisk. |
| Vše funguje jen s otevřeným víkem | Zkontroluj skřípnutý kabel, zasunutí USB a tlak na modul. Víko nedotahuj šrouby proti odporu. |

Jde o diagnostické tipy, ne o soupis ověřených závad. Pro [hlášení problému](https://github.com/michame78/esp32-beatnik/issues/new) přidej variantu, fotku zapojení bez soukromých údajů a přesný krok, ve kterém se výsledek odlišuje.
