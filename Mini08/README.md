# Mini 08 · bez šroubků

> **Oprava:** Z podložek Upgrade a A1 Mono odeber hlavu 01 a vytiskni [zesílenou hlavu Mini 09](../Mini09/Mini09-Head-A1.3mf). Původní plášť se při tisku může rozdělit. Víko 02 a zbylé díly ponech.

Pokud už máš Mini 07, schovej si **pojistku displeje 03 a sluchátka 04**. Vytiskni jen sadu Upgrade. Hlava 01 a víko 02 musí být obojí z Mini 08: stará hlava nemá okénka pro západky.

![Zapuštěné srdce, víko s držákem a detail západek](Mini08.png)

## Vyber jednu podložku

| 3MF pro Bambu Lab A1 | Obsah | Odhad Bambu Studio | PLA |
|---|---|---:|---:|
| [Click](Mini08-Click.3mf) | Zkušební stěna a háček, nepatří do figurky | 30 min | 4,56 g |
| [C3](Mini08-C3.3mf) | Samotné víko 02 na vyzkoušení desky, pinů a kabelu | 46 min | 10,91 g |
| [Upgrade](Mini08-Upgrade.3mf) | Hlava 01, víko 02 a mikina 05 | 2 h 42 min | 58,51 g |
| [A1 Mono](Mini08-A1-Mono.3mf) | Kompletní figurka 01–05 | 3 h 17 min | 71,29 g |

Jedna barva, bez AMS. Otevři jako projekt a nech měřítko 100 %. Tryska 0,4 mm, vrstva 0,20 mm. Pokud už máš víko z testu C3, před tiskem sady ho z podložky odeber. [Jednotlivé STL](STL/)

**Nejdřív zkus Click.** Očisti okénko a náběh háčku. Široké patky patří na opačné konce. Zasuň háček výstupkem k okénku, potom ho přes okénko lehce zatlač dovnitř a vysuň. Vyztužený vzorek slouží ke kontrole rozměrů a pružení, nenahrazuje test celé skořepiny. Pokud zbělá nebo nejde uvolnit, nepáč ho. Před tiskem celé hlavy zkontroluj zbytky podpor a šířku první vrstvy.

## Montáž

1. Odpoj napájení. Podpory kolem sloupků a západek odstřihuj po částech. Srdce je vyhloubené 0,9 mm do zesílené mikiny, nevyčnívá jako samostatný dílek.
2. Do hlavy vlož kulatý GC9A01 (38 × 45,5 mm včetně výstupku) piny dolů. Nasaď pojistku 03 na dva kolíky, otevřenou stranou dolů. Při zavření ji zezadu jistí sloupky víka. Na sklo netlač a displej nelep.
3. ESP32-C3 polož shora mezi bočnice, USB-C k otvoru. Pokud konektor přesahuje desku, vlož ho mírně šikmo jako první a desku pak polož. Obě řady pinů patří do volných kanálků. Místo pružného jazýčku je uprostřed pevná opěra vysoká 5,6 mm spojená příčkou s oběma boky. Nic neohýbej. Zkus konektor nasucho a ověř, že pájené spoje nenarážejí. Desku zajisti kouskem **0,4mm nevodivé oboustranné pásky** jen na plochém středu spodku desky mimo součástky. Nepoužívej silnou pěnovou pásku, posunula by USB mimo otvor.
4. Připoj vodiče Dupont a veď je mimo sloupky a háčky. Srovnej čtyři vodicí čepy a zasuň víko rovně, až obě západky zaskočí. Pokud víko klade odpor, vytáhni ho a zkontroluj kabely. Netlač přes displej.
5. Usaď hlavu na kolíky mikiny. Pokud spoj nedrží, zajisti ho tenkou oboustrannou páskou. Nasuň sluchátka zezadu. **Nelep je** – zakrývají přístup k západkám.

**Zkouška víka:** Před nasazením sluchátek na sestaveném kusu podrž hlavu a vytáhni odpojený USB kabel rovně za konektor. Víko nesmí vyskočit. Pokud se hýbe, zkontroluj oba zuby v okénkách. Při běžném odpojování přidržuj víko.

**Otevření:** Odpoj USB, stáhni sluchátka a tupým plastovým nástrojem zlehka stlač obě západky směrem ke středu jen tolik, aby zub minul stěnu (asi 1 mm). Víko pomalu vysuň, aby se nenapnuly vodiče.

## Co je ověřené

Sedlo displeje odpovídá vyzkoušené Mini 07. [Geometrické kontroly](../check_mini08.py) kontrolují souvislost dílů, prostor pro desku, záběr háčků a materiál za srdcem. Všechny čtyři projekty prošly slicerem. Pružnost západek, držení konkrétní desky a odolnost po odstranění podpor musí ještě potvrdit fyzický výtisk.