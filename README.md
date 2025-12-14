# RSA šifrování s Tkinter GUI

Jednoduchá desktopová aplikace v Pythonu demonstrující generování klíčů RSA, šifrování a dešifrování textu včetně zobrazení binárních reprezentací. Vše běží v GUI postaveném na Tkinteru (`RSA.py`).

## Požadavky
- Python 3.9+ (kvůli `math`, `random`, `tkinter`)
- Tkinter bývá součástí standardní instalace Pythonu. Pokud chybí, doinstalujte balíček `python3-tk` dle vaší platformy.

## Spuštění
```bash
python RSA.py
```
Aplikace otevře okno s poli pro veřejný a soukromý klíč, textovým vstupem a výstupy pro výsledný i binární tvar zprávy.

## Použití
1. **Generování klíčů** – klikněte na `Generate Keys`. Vygeneruje se pár klíčů (n, e) a (n, d) z velkých náhodných prvočísel v rozsahu ~1e11–1e12.
2. **Šifrování** – vyplňte veřejný klíč `n` a `e`, do pole „Input Text“ napište zprávu a stiskněte `Encrypt`. Výsledek se zobrazí jako seznam čísel i v binární podobě.
3. **Dešifrování** – vyplňte soukromý klíč `n` a `d`, vložte šifrovaný seznam (již je předvyplněn po šifrování) a stiskněte `Decrypt`. Výstupem je původní text i jeho binární tvar.

## Limity a poznámky
- Implementace je vzdělávací: generuje klíče bez pokročilých testů prvočíselnosti a bez paddingu, proto není bezpečná pro reálné použití.
- Klíče se losují lokálně; aplikace neukládá ani neposílá data mimo zařízení.
