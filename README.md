![Beatnik C3 v červené mikině střídá 20 výrazů na kulatém displeji](docs/beatnik.gif)

# Beatnik C3 · stolní figurka s animovanýma očima

Beatnik se směje, špulí pusu, občas vyplázne jazyk a ve spánku mu nad víčkem stoupají malá Z. Sedí na stole, rozhlíží se a občas na tebe mrkne. Když ho necháš být, střídá 20 výrazů. Tlačítkem **BOOT** mu můžeš vybrat jeden výraz až do dalšího stisku nebo restartu. Sluchátka jsou součástí výtisku, nehrají. Všechno, co se na obličeji děje, kreslí malá deska ESP32-C3 bez telefonu, Wi-Fi nebo paměťové karty.

**[Začít se stavbou](docs/stavba.md)** · **[Stáhnout celý projekt](https://github.com/michame78/esp32-beatnik/archive/refs/heads/main.zip)** · [Tisk na A1](EasyPrint/README.md) · [Firmware](firmware/README.md) · [English guide](docs/english.md)

### [Mini 10 – zesílená hlava se zkoseným lemem bez podpěr kolem displeje](Mini10/README.md)

[Stáhnout náhradní hlavu pro A1](Mini10/Mini10-Head-A1.3mf). V sadách Mini 08 před tiskem vynech původní hlavu 01 a místo ní vytiskni tuto. Ostatní díly se nemění.

### [Mini 08 – bez šroubků, s pevnou opěrou ESP32-C3](Mini08/README.md)

Víko drží dvě západky pod sluchátky. Srdíčko je zapuštěné do mikiny. Z Mini 07 využiješ pojistku displeje a sluchátka. [Test západky](Mini08/Mini08-Click.3mf) · [Jen víko s držákem](Mini08/Mini08-C3.3mf) · [Upgrade z Mini 07](Mini08/Mini08-Upgrade.3mf) · [Celý model A1](Mini08/Mini08-A1-Mono.3mf)

### [Mini 07 – oprava pro kulatý GC9A01 s výstupkem 38 × 45,5 mm](Mini07/README.md)

Pro variantu se šroubky a sedmipinovým výstupkem použij **Mini 07**, ne hlavu Mini 06. [Měrka na 23 minut](Mini07/Mini07-Fit.3mf) · [Opravná sada](Mini07/Mini07-Repair.3mf) · [Celý model A1](Mini07/Mini07-A1-Mono.3mf)

### [Mini 06 – jednobarevný zkušební tisk pro A1](Mini06/README.md)

Kulatá PCB Ø 39,5 mm, stávající kabely Dupont, pět dílů na jedné podložce. [Stáhnout 3MF](https://github.com/michame78/esp32-beatnik/raw/refs/heads/main/Mini06/Mini06-A1-Mono.3mf) · [Srovnání velikosti](Mini06/Mini06.png) · [Montáž](Mini06/README.md#složení)

> První tisk Easy Print 05 ukázal, že piny C3 překážejí v držáku a displej potřebuje jištění. Mini 06 proto používá otevřený držák a přišroubovaný kroužek. Slicování Mini prošlo, fyzická montáž se teprve ověří. Níže je původní Easy Print 05 pro dvě varianty desky. [Statický obrázek](docs/beatnik.png)

## Co potřebuješ na první večer

Pokud máš **ESP32-C3 SuperMini, sedmipinový GC9A01 1,28″ a datový kabel USB-C**, můžeš začít bez tiskárny. Zapoj displej, nahraj Eyes a zkontroluj orientaci obrazu. Teprve potom má smysl řešit, kam v hlavě povedou vodiče.

| Chci… | Kde začít |
|---|---|
| Vidět Beatnika ze všech stran | [Stáhnout 3D model pětidílné sestavy](https://github.com/michame78/esp32-beatnik/raw/refs/heads/main/EasyPrint/EasyPrint.glb) |
| Zjistit, co koupit a jak to zapojit | [Seznam součástek, schéma a kontrola před zapnutím](docs/stavba.md) |
| Použít elektroniku ze Sauron Eye | [Stejné zapojení, postup přehrání a návrat ze zálohy](firmware/README.md) |
| Tisknout bez AMS | [Tři jednobarevné projekty pro A1](EasyPrint/README.md) |
| Použít vlastní slicer | [Samostatné STL v tiskové orientaci](EasyPrint/STL) |
| Upravit rozměry nebo přidat výraz | [Mapa zdrojových souborů a testy](docs/vyvoj.md) |

## Easy Print 05 · pět dílů, tři barvy

![Sestavený Beatnik a pět samostatných dílů: hlava, zadní víko, štít, sluchátka a tělo](EasyPrint/EasyPrint.png)

Největší rozdíl oproti starší verzi poznáš při montáži. Sluchátka se nasunou zezadu jako jeden díl. Boty, tlapky i šňůrky jsou součástí mikiny a černý štít zároveň zakrývá světlý okraj kolem skla. ESP32 sedí na zadním víku. Když ho odšroubuješ, dostaneš se k elektronice bez rozlepování celé figurky.

**Rozměry:** 92,2 mm na šířku, 107,6 mm na výšku a 60,2 mm do hloubky. Napájení přes USB-C zezadu. V těle zůstává volná kapsa; baterie ani nabíjení nejsou potřeba ani součástí návrhu napájení.

### Nejdřív otoč displej

Zepředu vypadají oba moduly stejně. Rozhoduje **deska plošných spojů pod sklem**. Na obrázku jsou oranžově zvýrazněná vodítka. Tisknou se spolu s hlavou, nejsou to další součástky.

![Pohled do hlav A a B zezadu, kruhová a obdélníková vodítka](docs/heads.png)

| Tvar PCB | Hlava pro tisk po barvách | Celá figurka na jedné desce |
|---|---|---|
| **A** · kulatá, Ø 39,5 mm | [Solo 1A – krémová](EasyPrint/Solo-1A-cream.3mf) | [AMS-A](EasyPrint/AMS-A.3mf) |
| **B** · obdélníková, 36 × 44,5 mm | [Solo 1B – krémová](EasyPrint/Solo-1B-cream.3mf) | [AMS-B](EasyPrint/AMS-B.3mf) |

U **Solo** k jedné vybrané hlavě přidej [grafitovou desku](EasyPrint/Solo-2-graphite.3mf) a [červenou desku](EasyPrint/Solo-3-red.3mf). U **AMS** už máš všech pět dílů v jediném souboru. Pokud máš jiný rozměr PCB nebo sklo mimo střed, nejprve [vyzkoušej malý vzorek](docs/stavba.md#zkouska).

### Proč tisknout po barvách, i když máš AMS Lite?

Každý díl má jednu barvu. Když je dáš na společnou podložku, tiskárna přepíná filament při stavbě stejných vrstev. U varianty A napočítalo Bambu Studio **338 výměn**. Při tisku po barvách není během jednotlivých úloh potřeba žádná.

| Bambu Lab A1 · varianta A | Čas podle sliceru | PLA včetně podpěr a proplachů |
|---|---:|---:|
| **Solo · tři úlohy** | **4 h 24 min** | **108 g** |
| AMS Lite · jedna úloha | 13 h 46 min | 240 g |

Profil: tryska 0,4 mm, vrstva 0,20 mm, tři stěny, 15 % gyroid. Časy nezahrnují ruční výměnu desek. [Přesné odhady pro A i B a návod k montáži](EasyPrint/README.md)

## Eyes 0.4 · od přivřených očí po srdíčka

![20 výrazů přímo z vykreslovacího kódu](firmware/eyes.png)

Beatnik začíná v režimu **AUTO**. První pohled drží 3,5 sekundy, další se mění po 3,5 až 7 sekundách. Když zavře oči, uprostřed mrknutí vymění výraz. V každém kole uvidíš všech 20 nálad, včetně rotujících spirál, kočičích očí, padajících slz a poskakujících not. Music je animace bez mikrofonu.

Krátký stisk **BOOT po startu** přepne na ruční výběr. Dalšími stisky projdeš všech 20 výrazů. Podržením BOOT na 0,9 s se vrátíš do AUTO. *Sleep* jsou zavřené oči, ne vypnutý displej. Základní deska je po sestavení uvnitř, proto si ovládání vyzkoušej před přišroubováním víka.

[Schéma zapojení](docs/zapojeni.png) · [Nahrání přes PlatformIO](firmware/README.md) · [Když displej nesvítí nebo má špatné barvy](docs/stavba.md#potize)

## Kterou verzi postavit?

| | Easy Print 05 | Studio 04 |
|---|---|---|
| Díly v jedné figurce | 5 | 17 |
| Proč ji zvolit | Méně lepení a žádné drobné koncovky | Samostatné šňůrky, mušle a otisky tlapek pro vlastní barevnou kombinaci |
| Podklady | [Projekty Bambu A1 a STL](EasyPrint/) | [Rozložená sestava a geometrické 3MF](docs/studio.md) |

Obě verze používají stejnou elektroniku. **Nemíchej jejich tiskové soubory** – například clona ze Studia je už v Easy Print součástí štítu.

## Původ projektu a zpětná vazba

Vzhled vychází z nápadu sedícího [Nea od Creative Chance](https://creative-chance.com/en-eur/products/neo-deskimon). Beatnik má vlastní CAD a firmware. Neobsahuje tiskové soubory ani software Creative Chance. Zapojení navazuje na [Sauron Eye, variantu A pro ESP32-C3](https://github.com/michame78/esp32-sauron-eye#-hardware--wiring).

Pokud Beatnika postavíš, [přidej zkušenost do Issues](https://github.com/michame78/esp32-beatnik/issues). Nejvíc pomůže fotka zadní strany displeje, rozměry PCB, typ tiskárny a informace, jestli šlo víko zavřít bez tlaku na kabel. Díky tomu půjde upravit konkrétní vodítko nebo otvor místo zvětšování celé figurky.