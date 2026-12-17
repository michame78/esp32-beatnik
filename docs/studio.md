[← Beatnik](../README.md) · [Jednodušší Easy Print](../EasyPrint/README.md)

# Studio 04 · 17 samostatných dílů

![Studio 04](../cover.png)

Studio zvol, pokud chceš jinou barvu šňůrek, lemování obličeje nebo tlapek bez výměn filamentu uprostřed vrstvy. Snazší tisk jednotlivých barev je vykoupený přesnějším lepením drobných dílů. Postavička měří **91,4 × 107 × 60,2 mm**. Elektronika je stejná jako v Easy Print.

![Přední a zadní pohled](../Beatnik.png)

[Návod a rozměry](../CTI-ME.txt) · [Sestava s ilustrací očí](../Studio04.glb) · [Pouze mechanika](../Beatnik.glb) · [Rozložený model](../Assembly.glb)

## Co otevřít ve sliceru

Zdejší 3MF jsou geometrie bez nastavení tiskárny, nikoli projekty A1. Použij plochu alespoň 180 × 180 mm, vlastní profil a zkontroluj podpěry. V případě dotazu načti díly jako samostatné objekty.

| Deska | Co na ní je |
|---|---|
| [0 – zkouška](../plates/0-fit-only.3mf) | Vyber vzorek odpovídající PCB, USB a clonu. Nemusíš tisknout oba vzorky. |
| [1A – kruh](../plates/1A-cream-round.3mf) **nebo** [1B – obdélník](../plates/1B-cream-rect.3mf) | Hlava, světlý lem a dvě šňůrky |
| [2 – červená](../plates/2-red.3mf) | Tělo, boty a otisky tlapek. Mikina je orientovaná sedací plochou dolů. |
| [3 – grafitová](../plates/3-graphite.3mf) | Zadní kryt, maska, clona a díly sluchátek |

![Rozložená mechanická sestava](../Assembly.png)

Čísla na obrázku odpovídají názvům STL **v kořeni repozitáře**. L a P značí dvojici, 01A a 01B jsou alternativy. Přilož si vše nasucho podle [postupu montáže](../CTI-ME.txt). Nejdřív se přesvědč, že lze odklopit víko a nic netlačí na sklo. Vodiče a první spuštění popisuje [elektronická část návodu](stavba.md).

## Starší návrhy

[Studio 01](https://github.com/michame78/esp32-beatnik/tree/e8949c1414957110b85d2ab40afb127948124c43) mělo světlé podrážky a žluté krytky. [Studio 02](https://github.com/michame78/esp32-beatnik/tree/b21bf0ca8dd89ed7ff6a973256a4ba8c1f653d85) dostalo přivřené oči a tlapky. [Studio 03](https://github.com/michame78/esp32-beatnik/tree/486b27198b2a2f86827b2107f36c456b7bc21896) zvedlo kapuci kolem hlavy. Studio 04 přidalo vodicí kolíky, samostatnou clonu a rozloženou sestavu. Easy Print 05 pak spojilo drobné díly do pěti celků.
