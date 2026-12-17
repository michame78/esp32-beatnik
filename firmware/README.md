# Beatnik Eyes 0.1 · prototyp

![Výstup rendereru RGB565](eyes.png)

ESP32-C3 SuperMini, 4 MB, GC9A01 SPI 240 × 240 bez samostatného BL. Bez Wi-Fi, karty, baterie a senzorů. Testováno na PC a přeloženo, nezkoušeno na fyzickém displeji.

Při vypnutém napájení spoj VCC s **3V3** (ne 5V), GND s GND, SCL → GPIO4, SDA → GPIO3, RES → GPIO0, DC → GPIO10 a CS → GPIO1. Napájej přes USB-C. Krátce stiskni BOOT (GPIO9) až po startu, ne při resetu.

Po zapnutí AUTO mění výraz každých 6 sekund. BOOT cyklí AUTO → Chill → Happy → Curious → Focus → Sleep → AUTO. První stisk tedy může jen podržet aktuální Chill. Sleep je výraz, ne úsporný režim. Reset vrací AUTO. Při otočené desce uprav `setRotation(0)` v `src/main.cpp` na 1, 2 nebo 3 a přelož znovu.

V adresáři `firmware`: `pio run -e esp32c3_round`. Pro nahrání `pio run -e esp32c3_round -t upload --upload-port COMx` s vlastním portem. Přepíše předchozí firmware, nejprve zálohuj původní flash nebo použij volnou desku. Sloučený FullFlash se zapisuje na 0x0, samotný `.pio/build/esp32c3_round/firmware.bin` tam nepatří. K návratu použij zálohu své desky.

Test na PC (C99, bez NDEBUG): `cc -std=c99 -Wall -Werror tests/eyes.c -o eyes` a spusť `./eyes`. Pro náhled zkompiluj a spusť obdobně `tests/render.c`, pak `python tests/preview.py` s Pillow 13. Zkontroluj na desce barvy, orientaci, dvě mrknutí krátce po sobě a všech šest pozic tlačítka.
