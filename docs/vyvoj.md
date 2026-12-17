[← Beatnik](../README.md) · [Tisk](../EasyPrint/README.md) · [Testy očí](../firmware/README.md)

# Jak upravit Beatnika

Pro samotný tisk stačí hotové 3MF nebo STL. Generátory spouštěj v samostatné kopii repozitáře: přepisují výstupy. Příklady počítají s PowerShellem v kořeni projektu a Pythonem 3.11.

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Když nesedí displej nebo USB

1. Změř desku pod sklem, polohu středu obrazu a zástrčku včetně plastu. Pokud nesedí jen konektor, neměň měřítko celé figurky. Změnily by se i otvory pro šrouby.
2. V [beatnik.py](../beatnik.py) najdeš společnou geometrii a rozměry. [easy.py](../easy.py) z ní skládá pět dílů Easy Print. Při změně společného základu zkontroluj také [Studio 04](studio.md).
3. Spusť `python check_easy.py` pro obě hlavy a `python check.py` pro původní sestavu. Kontrola sítí a vzájemné polohy dílů nenahradí [tisk zkušebního vzorku](stavba.md#zkouska).
4. [a1.py](../a1.py) vytváří STL a projekty 3MF. Potřebuje profily BBL z instalace Bambu Studia ve `C:\Program Files\Bambu Studio`. Spusť `python a1.py`, otevři nové projekty jako projekty a znovu je naslicuj. Původní odhady spotřeby po změně geometrie neplatí.
5. `python foto_easy.py` obnoví náhled sestavy. K vykreslování potřebuješ OpenGL a písmo Arial.

## Když chceš jiný výraz

Tvar očí kreslí funkce `pixel` v [eyes.h](../firmware/src/eyes.h). Začni změnou jednoho stávajícího výrazu. V [main.cpp](../firmware/src/main.cpp) najdeš obsluhu displeje a tlačítka. Při přidání nové nálady zkontroluj i ruční cyklus, AUTO, [testy a náhledy](../firmware/tests/) a popisky v dokumentaci. [Postup sestavení firmwaru](../firmware/README.md).

## Jak vzniká animace v README

[demo.c](demo.c) vykreslí oči do `demo.raw`. [docs_art.py](../docs_art.py) je zasadí do pohledu na CAD, zkrátí čekání mezi výrazy a vytvoří i obrázky pro návod. Potřebuješ překladač C99, OpenGL 3.3 a písma Windows. Příklad s GCC:

```powershell
gcc -std=c99 -O1 docs/demo.c -o demo.exe
.\demo.exe
python docs_art.py
```

Do Gitu patří výsledný GIF, PNG a zdroje, nikoli `demo.exe` ani `demo.raw`. Po úpravě pinů zkontroluj schéma i tabulky v obou jazycích, nejsou automaticky odvozené z konfigurace desky.
