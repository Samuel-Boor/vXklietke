# Vianoce v škole (9.B)

Kreslená vianočná hra z našej triedy. Hrá sa v prehliadači a ide aj offline.

**Hrať:** https://samuel-boor.github.io/vXklietke/

## Na iPhone (aj bez internetu)
1. Otvor odkaz v **Safari** (nie v Chrome).
2. Klikni **Zdieľať** (štvorček so šípkou) → **Pridať na plochu**.
3. Otvor hru z plochy raz s internetom. Potom ide aj v lietadlovom režime.

## Aktualizácia hry
```
python3 nastroje/zostav.py CESTA/K/novej/index.html
git add -A && git commit -m "Nová verzia hry" && git push
```
Skript vloží do hry offline režim a zmení verziu v `sw.js`. Telefón si novú verziu
stiahne, keď hru otvoríš s internetom (niekedy treba hru zavrieť a otvoriť ešte raz).

Ikony: `python3 nastroje/ikony.py`
