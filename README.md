![Beatnik C3 – Studio 03, náhled z CAD](cover.png)

# Beatnik C3 • Studio 03

[Beatnik Eyes 0.1 – firmware a zapojení](firmware/README.md)

![Pět výrazů](firmware/eyes.png)

[Stáhnout celý projekt (ZIP)](https://github.com/michame78/esp32-beatnik/archive/refs/heads/main.zip) · [Návod k sestavení](CTI-ME.txt) · [3D model (GLB)](Beatnik.glb)

Sedící stolní figurka pro **ESP32-C3 SuperMini + GC9A01 1,28″**. Vlastní model inspirovaný [Neo od Creative Chance](https://creative-chance.com/en-eur/products/neo-deskimon), s vytaženou kapucí, překříženým límcem, ekvalizéry a stopami na chodidlech. Neobsahuje jejich tiskové soubory ani software. Oči jsou ilustrace v náhledu.

![Pohled zepředu, z boku a zezadu](Beatnik.png)

**91,4 × 107 × 60,2 mm** · [Studio 02](https://github.com/michame78/esp32-beatnik/tree/b21bf0ca8dd89ed7ff6a973256a4ba8c1f653d85) · [výchozí Studio 01](https://github.com/michame78/esp32-beatnik/tree/e8949c1414957110b85d2ab40afb127948124c43)

## Než začneš tisknout

1. Vytiskni [test USB](test_USB.stl) a [A pro kruhovou PCB Ø39,5](test_A.stl) nebo [B pro PCB 36 × 44,5](test_B.stl). Ověř konektor, vývody a polohu skla.
2. Zvol právě jednu hlavu 01A nebo 01B, k ní 02–10 včetně obou stran. Napájení USB-C; v těle je jen prostor pro volitelnou baterii, nikoli nabíjecí obvod.
3. V Pythonu 3.11 nainstaluj `pip install -r requirements.txt`. `python beatnik.py` vygeneruje STL a prověří objemy a kolize. `python check.py` kontroluje kontakty, `python sestava.py` vyrobí GLB. Volitelný `python foto.py` vyžaduje OpenGL a Windows Arial.

Prototyp bez fyzické zkoušky. Zapojení podle [Sauron Eye, Option A](https://github.com/michame78/esp32-sauron-eye#-hardware--wiring).
