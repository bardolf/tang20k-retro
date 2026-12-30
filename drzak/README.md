# Držák Tang Nano 20K + Pico

Desky leží součástkami nahoru, 23 mm nad základnou. Dupont kabely visí pod nimi a k pinům je přístup ze stran.
Nahoře zůstává volné: tlačítka S1/S2, LEDky, HDMI, USB-C a microSD (karta se zasouvá zespodu od konce s USB-C).

- **Tang:** zespodu ho nesou 4 malé opěrky v rozích (mezi koncem desky a krajním pinem). Shora ho drží
  - překlad přes připájené piny č. 3, mezi tlačítky S1/S2 a FPGA. LEDky zůstanou vidět.
  - překlad přes HDMI konektor, který tlačí na rohy desky přímo nad opěrkami.
- **Pico:** sedí na 4 sloupcích s kolíky v dírách. Shora ho drží 2 stejné překlady.

Rozměry Tangu jsou z oficiálního výkresu (`docs/pinout/tang_nano_20k_rozmery_v3921.pdf`), Pica z datasheetu.

## Díly (`stl/`)

| Soubor | Kusů | Pozn. |
|---|---|---|
| `zakladna.stl` | 1 | bez podpor, opěrky jsou zespodu zkosené |
| `preklad_tang_cip.stl` | 1 | tiskne se horní plochou dolů |
| `preklad_tang_hdmi.stl` | 1 | dtto |
| `preklad_pico.stl` | 2 | dtto |
| `zkouska.stl` | – | jen roh základny u USB-C Tangu: rychlý tisk na vyzkoušení opěrek |

Šrouby: 8× M3 × 10 s hlavou do průměru 6 mm.
Matice: 8× zatavovací M3 (Olimex NUT-M3-SINK, vnější průměr 5, délka 6,5), díry 4,6 mm, hloubka 8 mm. Stejné jako u krabičky v absolventské práci.

## Změřené rozměry

- `t_pin_nad` = 1,4 (změřeno): o kolik vyčnívají piny i s cínem nad horní stranu Tangu.
- HDMI konektor 5,8 mm nad deskou (změřeno), oblouk překladu je 7,5 mm nad deskou.

Po změně se díly přegenerují:
`for d in zakladna preklad_tang_cip preklad_tang_hdmi preklad_pico zkouska; do openscad -D "dil=\"$d\"" -o stl/$d.stl drzak.scad; done`

## Skládání

1. Zatav matice do 8 sloupků, zarovnat s vrškem sloupku (vyčnívat smí nejvýš 0,5 mm).
2. Nasaď dupont kabely na piny.
3. Polož Tang rohy na opěrky a Pico na kolíky.
4. Přišroubuj překlady. Stačí s citem: překlad přes HDMI a překlady Pica stlačí desku o 0,3 mm, překlad u FPGA jen o 0,1 mm.

Náhledy jsou v `nahled/`.
