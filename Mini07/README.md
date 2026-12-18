[← Beatnik](../README.md) · [Zapojení](../docs/zapojeni.png) · [Firmware](../firmware/README.md)

# Mini 07 • kulatá PCB s výstupkem pro 7 pinů

![Mini 07, zkouška v měrce a pohled do hlavy](Mini07.png)

Mini 06 počítal s diskem bez spodního výstupku. Modul široký 38 mm je ale **45,5 mm vysoký**. U původního okénka scházelo dole 4,25 mm. Nové okénko je o 5,15 mm výš, takže pod deskou zbývá nominálně 0,9 mm. Neměň měřítko ve sliceru.

## Vyber jeden projekt pro Bambu Lab A1

| 3MF | Co tiskne | Čas | PLA |
|---|---|---:|---:|
| [Fit](Mini07-Fit.3mf) | Nejdřív zkouška: přední řez hlavou 00 a skutečná pojistka 03 | 23 min 6 s | 5,96 g |
| [Repair](Mini07-Repair.3mf) | K již vytištěné Mini 06: nová hlava 01 a pojistka 03 | 1 h 15 min 11 s | 27,87 g |
| [A1 Mono](Mini07-A1-Mono.3mf) | Celá postavička od začátku, pět dílů bez měrky | 3 h 3 min 17 s | 67,50 g |

Každý projekt má jednu podložku, PLA Basic, jednu barvu bez výměn, trysku 0,4 mm, vrstvu 0,20 mm a automatické stromové podpěry. Jde o odhady po slicování, ne změřený tisk. Otevři jako projekt, nastav skutečný plát a filament a naslicuj. Tradiční časosběr vypni. Měrka 00 se do figurky nemontuje. Pokud už máš pojistku z měrky, můžeš v Repair odebrat 03 nebo vzít [jen STL hlavy](STL/01_head.stl).

## Zkouška bez pájení

1. Odpoj USB. Odstraň podpěry, otřepy a zbytky první vrstvy. Vlož displej sklem k otvoru. Řada pinů patří **k plochému spodku**, piny míří dozadu k víku. Deska musí dosednout bez tlaku na sklo. Ověř pájené konce zepředu i volný okraj displeje.
2. Nasaď pojistku 03 otevřenou stranou dolů, nejprve bez šroubů. Zkontroluj, že nekoliduje s osazenými součástkami. Přichyť dvěma samořeznými šrouby do plastu cca 2 × 6 mm, ručně do bočních sloupků, ne do děr PCB. Nezaměň za delší šrouby víka. Neutahuj proti sklu. U tenčího modulu vymez vůli pouze na volném okraji PCB nelepivou měkkou podložkou.
3. Nasaď konektory Dupont. Pokud něco drhne, nepoužívej sílu. Zkontroluj, zda je výstupek uprostřed, modul sedí rovně a spojům nepřekáží plast. Měrka ověřuje přední uložení, nikoli délku a ohyb kabelů při zavírání víka.
4. Z Mini 06 použij **02 víko s držákem C3, 04 sluchátka a 05 mikinu**. Postup pro tyto části je [zde](../Mini06/README.md#složení). Před zavřením ověř obraz a volný pohyb vodičů. Víko nesmí vyžadovat stažení silou. Upevni ho čtyřmi šrouby cca 2 × 8 mm.

## Meze ověření

Výkres: PCB 38 × 45,5 × 1,6 mm, dolní jazýček 22,92 × 11,32 mm, rozteč 2,54 mm, aktivní plocha Ø 32,40 mm, BL šířka 35,6 ± 0,1 mm, TFT 1,50 ± 0,10 mm. Kontrola používá obálku konektoru s Duponty 20 × 3,7 × 22 mm, prostor pro přední konce pinů a 1,2 mm pro SMD mimo dosedací okraj. Nelze zaručit skutečnou polohu součástek, lepicí vrstvy, kabeláž a výrobní tolerance. Fyzické usazení Mini 07 zatím neověřeno.

[Model](../mini07.py) · [Geometrické kontroly](../check_mini07.py) · [Generátor A1](../build_mini07.py) · [Náhled](../foto_mini07.py)
