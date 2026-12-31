# tang20k-retro

Amiga 1200 a Commodore 64 na FPGA desce Sipeed Tang Nano 20K.
Raspberry Pi Pico obsluhuje USB klávesnici, myš, gamepad a menu.
Jádra jsou [NanoMig](https://github.com/MiSTle-Dev/NanoMig) (Amiga) a [C64Nano](https://github.com/MiSTle-Dev/C64Nano) (C64), na Picu běží [FPGA-Companion](https://github.com/MiSTle-Dev/FPGA-Companion).

## Obsah

| Cesta | Co to je |
|---|---|
| [`NAVOD.md`](NAVOD.md) | postup krok za krokem: nahrání jader, firmware Pica, zapojení, microSD karta |
| [`BOM.md`](BOM.md) | seznam dílů s cenami |
| [`tang.sh`](tang.sh) | nahrávání do Tangu přes openFPGALoader (`./tang.sh` vypíše příkazy) |
| [`docs/zapojeni_tang_pico.pdf`](docs/zapojeni_tang_pico.pdf) | zapojení Tang + Pico: pohled shora, zdola a kontrolní tabulka |
| [`docs/pinout/`](docs/pinout/) | pinouty, rozměrový výkres Tangu a generátor PDF se zapojením |
| [`drzak/`](drzak/) | 3D tisknutelný držák obou desek (OpenSCAD, STL, náhledy) |
| [`hello/`](hello/) | první test desky: běžící světlo na LEDkách, přeložené otevřeným toolchainem |
| [`firmware/pico/microUSB-OTG.patch`](firmware/pico/microUSB-OTG.patch) | úprava FPGA-Companion pro USB přes vlastní micro-USB port Pica (OTG redukce) |
| [`test/gamepad.py`](test/gamepad.py) | test gamepadu na Linuxu: pozná ho firmware Pica? A živě páčky a tlačítka |
| [`test/hub_gamepad.py`](test/hub_gamepad.py) | test USB hubu a všech gamepadů najednou: co uvidí Amiga, limity Pica, výpadky |
| [`hry/amiga/adf/README.md`](hry/amiga/adf/README.md) | volně dostupné diskety pro Amigu vhodné pro děti |

## Co v repozitáři není

Necommitují se kvůli velikosti nebo licenci (viz `.gitignore`):
- ROM: Kickstart, C64, 1541,
- hry a obrazy disků,
- stažené firmware (`.fs`, `.uf2`),
- nástroje (OSS CAD Suite).

Stahují se z výše odkazovaných projektů. Postup pro Amigu je v [návodu na myretrocorner.uk](https://myretrocorner.uk/articles/the-ultimate-tang-nano-20k-amiga-guide-nanomig-aga-ags-setup).

## Zapojení v kostce

| Signál | Tang | Pico |
|---|---|---|
| 5V | 5V | VBUS (pin 40) |
| GND | GND | GND (pin 38) |
| MISO | 42 | GP16 (pin 21) |
| MOSI | 41 | GP19 (pin 25) |
| CSn | 56 | GP17 (pin 22) |
| SCK | 54 | GP18 (pin 24) |
| INTn | 51 | GP22 (pin 29) |
