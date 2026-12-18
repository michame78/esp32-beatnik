[← Beatnik](../README.md) · [Firmware](../firmware/README.md) · [Schéma zapojení](../docs/zapojeni.png)

# Beatnik Mini 06 • první zkušební tisk

> Má modul dole jazýček se sedmi piny a celkovou výšku 45,5 mm? Použij [Mini 07](../Mini07/README.md). U Mini 06 tato deska naráží do dna.

**[Stáhnout 3MF pro A1](https://github.com/michame78/esp32-beatnik/raw/refs/heads/main/Mini06/Mini06-A1-Mono.3mf)** · [Samostatné STL](STL/)

Pět dílů na jedné podložce. Výška 85,4 mm, šířka 79,9 mm včetně sluchátek, hloubka 52,2 mm. Pouze pro kulatou desku displeje GC9A01, ne obdélníkovou. Model nevyžaduje pájení, pokud už mají obě desky osazené piny. Použij stávající propojky Dupont. Nezmenšuj v sliceru, zmenšily by se i otvory pro elektroniku.

![Mini a původní model ve stejném měřítku](Mini06.png)

## Tisk bez AMS

V Bambu Studiu otevři **3MF jako projekt**, ne jako samotnou geometrii. A1, tryska 0,4 mm, PLA Basic, vrstva 0,20 mm, 3 stěny, 15 % gyroid, automatické stromové podpěry. Vyber skutečně založený filament a správný plát. Orientaci ponech, znovu naslicuj. Pro externí cívku vypni použití AMS. Tradiční časosběr nech vypnutý. Ověřený odhad: 3 h 00 min 22 s, 67,98 g včetně podpěr, 0 výměn. Není to G-code.

## Složení

![Pohled do hlavy a na jednotlivé díly](Montaz.png)

1. Odpoj USB. Odstraň podpěry, hlavně z vedení desky, otvoru USB a sluchátek. Nejdřív vše vyzkoušej nasucho. Na připevnění připrav samořezné šrouby do plastu: **2× 2 × 6 mm** pro displej a **4× 2 × 8 mm** pro víko. Nezaměň délky. Pilotní otvory mají Ø 1,7 mm. Dotahuj ručně bez síly.
2. **01 hlava, 03 pojistka.** Vlož kulatou desku sklem dopředu, piny dolů směrem k mikině a dozadu k víku. Nasuň otevřený kroužek výřezem dolů, přichyť jej dvěma krátkými šroubky po stranách. Kroužek má zachytit okraj desky, ne tlačit na sklo. Mezi dosedací plochou a pojistkou je 5,4 mm. U tenčího modulu případnou vůli vyrovnej měkkou nelepivou podložkou pouze na volném okraji PCB. Pokud se kroužek zvedá, nepřitahuj ho silou. Konektory připoj až po nasazení kroužku.
3. **02 záda.** USB je nad větracími otvory. SuperMini podsuň mezi vodítka směrem k otvoru USB-C, součástkami nahoru a řadami pinů dolů vedle úzkého středového můstku. Při zasouvání můžeš volný konec můstku lehce stlačit. Zkontroluj polohu konektoru i návrat dorazu; nepáči přes piny. Potom připoj propojky podle schématu. Vyzkoušej obraz ještě před zavřením.
4. Znovu odpoj USB. Vodiče veď po stranách volným obloukem mimo sloupky šroubů. Víko musí dosednout samo, nikoli tahem šroubů. Použij čtyři delší šrouby. **04 sluchátka** nasuň zezadu, **05 mikinu** usaď zespodu na kolíky. Jsou to vodítka, ne zámky; po ověření lze tyto dva spoje zajistit tenkou oboustrannou páskou. Displej je zajištěn mechanicky.

## Co je zatím ověřeno

Digitální kontrola: pět uzavřených těles, vzájemné kolize, vybrané polohy zasouvání, kruhová PCB Ø 39,5 mm, C3 18 × 23 mm, modelové řady konektorů s roztečí řad 15,24 mm a prostorem 18 mm pod deskou, spodní konektor displeje 20 × 5 × 20 mm. Volné ohyby vodičů ani pružnost PLA simulované nejsou. První fyzický test Mini 06 teprve čeká. Díly nemíchej s Easy Print 05.

Z kořene repozitáře: `python check_mini06.py`, `python build_mini06.py` (Windows a Bambu Studio), `python foto_mini06.py` (OpenGL, Arial). [Závislosti](../requirements.txt).
