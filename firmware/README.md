[← Beatnik](../README.md) · [Zapojení a diagnostika](../docs/stavba.md) · [Zdroj očí](src/eyes.h)

# Beatnik Eyes 0.4

![20 výrazů, výstup funkce pixel](eyes.png)

Firmware pro **ESP32-C3 SuperMini, 4 MB flash** a externí sedmipinový **GC9A01 240 × 240**. Nepotřebuje připojení k síti, hodiny, paměťovou kartu ani senzor. Netýká se variant S3 s integrovaným displejem. Překlad a testy na počítači prošly; na fyzickém displeji zatím neověřeno.

Obličej je bez nosu. Při pohledu stranou se zvědavému Beatnikovi víc otevře oko ve směru pohledu. Při smíchu se pohupuje, ve spánku se přestane rozhlížet a nad víčkem stoupají písmena Z. U Hearts se nad očima vznáší malé srdce.

Inspirace pohybem: [FluxGarage RoboEyes](https://github.com/FluxGarage/RoboEyes) a [Adafruit Uncanny Eyes](https://github.com/adafruit/Uncanny_Eyes). Vykreslování je vlastní.

![Šest animovaných výrazů](moods.gif)

Music používá vlastní časovač, nikoli mikrofon.

## Ovládání

| Režim | Co uvidíš |
|---|---|
| AUTO | Výchozí režim. První Chill trvá 3,5 s. Každý cyklus vystřídá všech 20 výrazů po 3,5 až 7 s. |
| Chill / Happy | Přivřená víčka / usměvavé oblouky |
| Curious / Focus | Otevřené oči / soustředěný pohled |
| Sleep / Playful | Zavřené oči / mrknutí levým okem |
| Surprise / Hearts | Duté kroužky / dvě růžová srdce |
| Spark / Cat | Třpytivé hvězdy / měnící se kočičí zornice |
| Sad / Angry | Padající slzy / rudé oči s obočím |
| Dizzy / Robot | Rotující spirály / zelený skener |
| Shy / Suspicious | Růžové tváře / nedůvěřivě přimhouřené oko |
| Laugh / Music | Smích / poskakující noty |
| Frost / Pirate | Ledové vločky / jedno oko s křížkem |

**Krátký stisk BOOT (GPIO 9) po startu** posune výběr o jednu pozici. Po Pirate následuje Chill. **Podrž BOOT 0,9 s** pro návrat do AUTO a novou náhodnou náladu. Ruční volba zachová mrkání a pohyb očí. Po resetu se výběr neukládá. Sleep není úsporný režim.

## Překlad a nahrání

1. Nainstaluj [PlatformIO Core](https://docs.platformio.org/en/latest/core/installation/index.html) nebo rozšíření PlatformIO pro VS Code. Otevři složku `firmware`, nikoli kořen s CAD modely. Při prvním překladu se stáhne platforma a knihovna LovyanGFX.
2. Zkontroluj [sedm vodičů](../docs/stavba.md). Na VCC displeje patří **3V3**. Pokud máš zapojení Sauron Eye pro C3 podle Option A, piny jsou shodné. Firmware je ale samostatná aplikace, ne další režim Sauron Eye.
3. V terminálu v adresáři `firmware` spusť:

```sh
pio run -e esp32c3_round
pio device list
```

[Konfigurace](platformio.ini) používá `lolin_c3_mini` jako profil pro C3, Arduino, platformu `espressif32@6.12.0` a `LovyanGFX@1.2.7`. Překlad nevyžaduje desku a sám nic nenahrává.

> **Před následujícím krokem:** Nahrání přepíše předchozí aplikaci. Použij volnou desku nebo si předem ulož úplnou zálohu flash mimo repozitář. Může obsahovat síťové údaje. Pro návrat včetně nastavení potřebuješ zálohu konkrétní desky, nestačí znovu přeložit aplikaci.

4. Nahraď `COMx` portem desky z výpisu. V Linuxu nebo macOS použij cestu k portu. Až potom spusť:

```sh
pio run -e esp32c3_round -t upload --upload-port COMx
```

PlatformIO řeší adresy za tebe. **Samotný `.pio/build/esp32c3_round/firmware.bin` nepatří na `0x0`.** Je to aplikace, nikoli celý obraz včetně bootloaderu. Tento postup nevyžaduje ruční slučování souborů.

5. Po startu ověř barvy a vystřídání nálad. Pokud máš modul otočený, uprav `screen.setRotation(0)` v [main.cpp](src/main.cpp) na 1, 2 nebo 3 a přelož znovu. [Další řešení potíží](../docs/stavba.md#potize).

## Jak obraz vzniká

- `pose()` vypočítá posun pohledu a otevření víček. Oči sdílejí okamžik mrknutí.
- `transition()` během 180 ms víčka zavře, v polovině vymění výraz a pak je otevře. `pickMood()` losuje z dosud nepoužitých výrazů.
- `pixel()` vrací barvu RGB565 pro jeden bod. Stejná funkce se používá pro testy a náhledy v dokumentaci.
- Smyčka v `main.cpp` posílá přes SPI 40 MHz jen obdélník 224 × 184 bodů, a to pouze při změně výrazu, otevření víček, směru pohledu nebo fáze animace. Zbytek panelu zůstává černý.

## Testování bez desky

Z adresáře `firmware` s překladačem C99 a Pythonem s Pillow 13:

```sh
cc -std=c99 -Wall -Werror -UNDEBUG tests/eyes.c -o eyes
./eyes
cc -std=c99 -Wall -Werror tests/layout.c -o layout
./layout
cc -std=c99 -Wall -Werror tests/render.c -o render
./render
python tests/preview.py
cc -std=c99 tests/moods.c -o moods
./moods
python tests/moods.py
```

Na Windows použij `eyes.exe` a `render.exe`. Testy kontrolují kreslicí oblast, tvary, přechod při mrknutí a odrušení tlačítka včetně přetečení časovače. Náhled `eyes.png` neověřuje skutečné zapojení, barvy konkrétního panelu ani obnovovací frekvenci.