# Seznam dílů (BOM)

Ceny v Kč s DPH bez poštovného, zjištěné 29.–31. 12. 2026. Tang je skutečně zaplacená cena.

| # | Díl | Ks | Cena | Odkud je cena |
|---|---|---|---|---|
| 1 | Sipeed Tang Nano 20K s připájenými piny | 1 | 1 231 | AliExpress |
| 2 | Raspberry Pi Pico H (RP2040, připájené piny) | 1 | 139 | RPiShop přes [Zboží.cz](https://www.zbozi.cz/hledani/?q=Raspberry%20Pi%20Pico%20H) |
| 3 | [Hub s vlastním napájením AXAGON HUE-S2BP](https://www.alza.cz/axagon-hue-s2bp-4-port-usb-3-0-charging-hub-d5216142.htm), adaptér v balení | 1 | 499 | Alza |
| 4 | microSD 64 GB, např. Kingston Canvas Select Plus | 1 | 398 | nejlevnější na [Zboží.cz](https://www.zbozi.cz/hledani/?q=microSDXC%2064GB%20Kingston%20Canvas%20Select%20Plus) |
| 5 | [Gamepad C-TECH Callon](https://www.alza.cz/gaming/c-tech-callon-d7616810.htm) | 1 | 159 | Alza |
| 6 | [Klávesnice Eternico KD1000 CZ/SK](https://www.alza.cz/eternico-essential-keyboard-wired-kd1000-cz-sk-d7546697.htm) | 1 | 149 | Alza |
| 7 | Myš Genius DX-120, drátová | 1 | 98 * | Alza |
| 8 | OTG redukce micro-USB (samec) → USB-A (samice) | 1 | 74 * | Alza |
| 9 | Kabel USB-C ↔ USB-C 1 m, **datový** | 1 | 149 | AlzaPower Core 60W |
| 10 | HDMI kabel 1,5 m | 1 | 47 | nejlevnější na [Zboží.cz](https://www.zbozi.cz/hledani/?q=PremiumCord%20KPHDME015) |
| | **Celkem** | | **2 943** | |

\* Cena z vyhledávače bez data, před nákupem ověřit.

## Na co pozor

- **Pico:** musí mít čip RP2040. Pico 2 (RP2350) ne, firmware v tomto repozitáři je pro RP2040.
- **Karta:** stačí i 32 GB, ale obraz AGS Classic (30,6 GB) na ní nechá jen asi 1,3 GB.
- **Hub:** musí mít vlastní napájení. Přes obyčejný hub nefungovaly klávesnice, myš a gamepad najednou.
- **Kabel USB-C:** musí být datový, nahrávají se přes něj jádra do Tangu.

## Obvykle už doma

- USB-C nabíječka 5 V pro Tang (hub má vlastní adaptér)
- datový kabel micro-USB do PC, jen na první nahrání Pica
- čtečka microSD, monitor nebo televize s HDMI

## Volitelné

- druhý gamepad pro hru ve dvou: 159
- držák z [`drzak/`](drzak/): PETG, 8× šroub M3×10, 8× zatavovací matice M3 (Olimex NUT-M3-SINK)
