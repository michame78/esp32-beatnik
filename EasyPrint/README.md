# Beatnik C3 • Easy Print 05 pro Bambu Lab A1

[← Beatnik](../README.md) · [Součástky a zapojení](../docs/stavba.md) · [Firmware](../firmware/README.md)

![Pět dílů](EasyPrint.png)

**Pět dílů v sestavě, 92,2 × 107,6 × 60,2 mm.** Dvě vzájemně alternativní hlavy pro GC9A01 1,28″. Vyber podle plošného spoje, ne skla. A = kruh Ø39,5 mm; B = obdélník 36 × 44,5 mm na výšku. Obě počítají s vystředěným displejem. Snímky očí jsou ilustrativní. [GLB mechaniky A](EasyPrint.glb) · [STL](STL)

## Volba tisku

V Bambu Studiu otevři **jako projekt**, ne jen jako geometrii. Profil Bambu Lab A1, tryska 0,4 mm, vrstva 0,20 mm Standard, Bambu PLA Basic, 3 stěny, 15 % gyroid a automatické stromové podpěry. Před tiskem zkontroluj skutečný materiál, podložku, mapování cívek, první vrstvu a přístup k podpěrám. Jde o projekty k naslicování, nikoli o G-code. Bez fyzické zkoušky.

**Doporučeno i s AMS Lite:** spusť postupně tři jednobarevné projekty. Mezi nimi sundej výtisky. Bez AMS vyměň cívku; s AMS vybírej příslušnou pozici. Barvu neměň během tisku.

1. Krémová – [Solo-1A](Solo-1A-cream.3mf) **nebo** [Solo-1B](Solo-1B-cream.3mf). Pouze hlava.
2. Grafitová – [Solo-2](Solo-2-graphite.3mf). Víko, štít s clonou a kompletní sluchátka.
3. Červená – [Solo-3](Solo-3-red.3mf). Mikina, šňůrky, boty a tlapky jsou jedno těleso.

**Jeden tisk s AMS Lite:** otevři [AMS-A](AMS-A.3mf) nebo [AMS-B](AMS-B.3mf). Přiřaď 1 krémovou, 2 grafitovou a 3 červenou. Při tisku po vrstvách počítej s 338 výměnami. Nepřepínej na pořadí po objektech bez nového ověření prostoru pro tiskovou hlavu.

| Varianta | Solo – součet tří desek | AMS Lite – jedna deska |
|---|---:|---:|
| A | 4:23:48 · 107,8 g | 13:45:30 · 240,0 g |
| B | 4:25:24 · 108,2 g | 13:46:49 · 240,3 g |

Odhady z Bambu Studio 02.09.02.65, včetně podpěr a proplachů, bez času ruční obsluhy. Všech šest souborů prošlo slicováním bez varovné zprávy. Změny profilu nebo kalibrace hodnoty změní.

## Montáž

1. Odstraň podpěry a nejprve sestav nasucho. Do otvoru hlavy zepředu zasuň osazení štítu 03 (přesah 2,1 mm, průhled Ø33,2). Po ověření přilep jen po obvodu. Nepoužívej vteřinové lepidlo v blízkosti displeje. Samostatnou clonu ani lem ze Studia 04 nepřidávej.
2. Zepředu při pohledu na figurku jsou tlapky dole a průchodka v hlavě míří dolů. **Sluchátka 04 nasuň zezadu před nasazením víka**, bez roztahování, plochou hranou dozadu. Zadní hrana je 8 mm před zadní rovinou hlavy bez víka. Nejde o zacvakávací zámek: vůle je asi 0,4 mm na každé straně. Po zkoušce použij tenkou pěnovou pásku na vnitřních plochách mušlí nebo pružné lepidlo vyplňující mezeru. Nelep víko.
3. Displej vlož zezadu do vodítek, vývody dolů. Před fixací ověř polohu a zajisti PCB jen na okrajích. C3 SuperMini usaď na polici víka, USB-C ven, součástky nahoru. Ověř zasunutí kabelu. Použij nízkou izolační pásku, ponech rezervu vodičů na vyjmutí víka. Napájení USB-C, uvnitř těla pouze rezerva pro případnou baterii, bez nabíjení.
4. Zapojení při odpojeném napájení: VCC → 3V3 (nikoli 5 V), GND → GND, SCL → 4, SDA → 3, RES → 0, DC → 10, CS → 1. Víko 02 přichyť čtyřmi samořeznými šrouby do plastu cca 2 × 8 mm (pilot Ø1,7 mm). Utahuj ručně bez násilí. Hlavu posaď shora na dva vodicí kolíky těla 05. Kolíky jen vymezují polohu; pro zajištění použij tenkou oboustrannou pásku mimo průchodky.

Zdroj v kořeni repozitáře: `python check_easy.py`, `python a1.py` (Windows, Bambu Studio v Program Files, generuje STL a projekty), `python foto_easy.py` (OpenGL, Arial). Závislosti v `requirements.txt`. Podklady Studio 04 v kořeni jsou alternativa, nesčítej je s Easy Print.
