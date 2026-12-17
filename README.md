# Beatnik C3 • Easy Print 05

![Pět dílů pro Bambu Lab A1](EasyPrint/EasyPrint.png)

**[Easy Print – projekty pro A1 s AMS Lite i bez něj, STL a návod](EasyPrint/README.md)** · [3D sestava](EasyPrint/EasyPrint.glb) · [ZIP celého repozitáře](https://github.com/michame78/esp32-beatnik/archive/refs/heads/main.zip)

Pro stavbu z pěti dílů použij pouze složku `EasyPrint`. Podle PCB vyber A (kruh Ø39,5 mm) nebo B (36 × 44,5 mm). Tři jednobarevné desky spotřebují přibližně 108 g PLA, společná tříbarevná deska přibližně 240 g. Odhady ze sliceru, zatím bez fyzického tisku.

[Beatnik Eyes 0.2 – firmware a zapojení](firmware/README.md)

![Osm výrazů](firmware/eyes.png)

## Alternativa: Studio 04 • 17 dílů

![Beatnik C3 – Studio 04](cover.png)

[Stáhnout celý projekt (ZIP)](https://github.com/michame78/esp32-beatnik/archive/refs/heads/main.zip) · [Návod k sestavení](CTI-ME.txt) · [Model s očima](Studio04.glb) · [Rozložená sestava](Assembly.glb)

Sedící stolní figurka pro **ESP32-C3 SuperMini + GC9A01 1,28″**. Vlastní model inspirovaný [Neo od Creative Chance](https://creative-chance.com/en-eur/products/neo-deskimon), s vytaženou kapucí, překříženým límcem, ekvalizéry a stopami na chodidlech. Neobsahuje jejich tiskové soubory ani software. Oči jsou ilustrace v náhledu.

![Pohled zepředu, z boku a zezadu](Beatnik.png)

**91,4 × 107 × 60,2 mm** · [Studio 02](https://github.com/michame78/esp32-beatnik/tree/b21bf0ca8dd89ed7ff6a973256a4ba8c1f653d85) · [výchozí Studio 01](https://github.com/michame78/esp32-beatnik/tree/e8949c1414957110b85d2ab40afb127948124c43)

## Sestava po dílech

![Rozložená sestava](Assembly.png)

[3MF pro slicer](plates) · [Mechanická sestava bez displeje](Beatnik.glb)

| Soubor | Obsah | Volba |
|---|---|---|
| 0 | Vzorky na kontrolu průhledu a USB | Volitelné |
| 1A / 1B | Krémové díly | Jedna varianta podle tvaru PCB |
| 2 | Mikina, boty a tlapky | Červená |
| 3 | Štít, clona, sluchátka a víko | Grafitová |

3MF obsahují geometrii bez profilu tiskárny. Výchozí plocha 180 × 180 mm. Uchycení hlavy má dva vodicí kolíky. Při sejmutí zadního víka odchází deska C3 s ním, ponech rezervu vodičů.

## Než začneš tisknout

1. Vytiskni [test USB](test_USB.stl) a [A pro kruhovou PCB Ø39,5](test_A.stl) nebo [B pro PCB 36 × 44,5](test_B.stl). Ověř konektor, vývody a polohu skla.
2. Zvol právě jednu hlavu 01A nebo 01B, k ní 02–12 včetně obou stran. Napájení USB-C; v těle je jen prostor pro volitelnou baterii, nikoli nabíjecí obvod.
3. V Pythonu 3.11 nainstaluj `pip install -r requirements.txt`. `python beatnik.py` vygeneruje STL a prověří objemy a kolize. `python check.py` kontroluje kontakty, `python fit.py` zkontroluje usazení a vybrané polohy demontáže, `python plates.py` rozloží 3MF a `python sestava.py` vyrobí GLB. Volitelný `python foto.py` vyžaduje OpenGL a Windows Arial.

Prototyp bez fyzické zkoušky. Zapojení podle [Sauron Eye, Option A](https://github.com/michame78/esp32-sauron-eye#-hardware--wiring).