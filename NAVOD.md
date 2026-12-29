# Tang Nano 20K jako Amiga 1200 (NanoMig + AGS)

Zdroj: https://myretrocorner.uk/articles/the-ultimate-tang-nano-20k-amiga-guide-nanomig-aga-ags-setup

## Co je co
- **Jádro (`firmware/tang/*.fs`)**: popis obvodů Amigy, který se nahraje do FPGA na Tangu.
- **FPGA-Companion (`firmware/pico/*.uf2`)**: program pro Pico. Obsluhuje USB klávesnici, myš, gamepady a menu (F12).
- **Kickstart (`roms/kickstart/`)**: ROM Amigy. Ukládá se do flash paměti Tangu, ne na SD kartu.
- **AGS**: obraz pevného disku s menu a hrami. Patří na microSD.

## Postup
1. **Tang samotný**, USB-C datovým kabelem do PC, nic dalšího nezapojeno:
   `./tang.sh detect`, pak `./tang.sh core` a `./tang.sh diagrom`.
   Potom připojit HDMI: má naběhnout DiagROM (diagnostika), tedy deska i obraz fungují.
2. **Pico samotné**: držet BOOTSEL, připojit k PC, na disk `RPI-RP2` zkopírovat
   `firmware/pico/fpga_companion_PICO_v1.4.38_microUSB-OTG.uf2`.
3. **Odpojit všechno od napájení** a zapojit 7 vodičů:

   Obrázek: `docs/zapojeni_tang_pico.pdf` (celé desky) nebo `docs/pinout/zapojeni_tang_pico.png` (oficiální rozložení pinů: `docs/pinout/`).

   | Signál | Tang | Pico |
   |---|---|---|
   | 5V | 5V | VBUS (pin 40) |
   | GND | GND | GND (pin 38) |
   | MISO | 42 | GP16 (pin 21) |
   | MOSI | 41 | GP19 (pin 25) |
   | CSn | 56 | GP17 (pin 22) |
   | SCK | 54 | GP18 (pin 24) |
   | INTn | 51 | GP22 (pin 29) |

   Čísla u Tangu jsou popisky na desce. 5V a GND nesmí být prohozené.
   Napájet jen Tang přes USB-C. Pico nikdy nepřipojovat k PC, dokud je propojené s Tangem.
4. **Kickstart**: uložit jako `roms/kickstart/kick31.rom` a spustit `./tang.sh kick31`
   (přepíše DiagROM). Volitelně `kick13.rom` a `./tang.sh kick13`.
5. **microSD 64 GB, exFAT**: obraz AGS přejmenovat z `.img` na `.hdf` a zkopírovat na kartu.
   - **Máme připravené**: `hry/amiga/ags/basic-hdf/AGS_Basic.hdf` (15,3 GB, z AGS_A1200_Basic v3.1, jeden disk s RDB). Stačí ho zkopírovat na kartu (stačí i 32 GB, exFAT) a v OSD ho vybrat jako DH0. Plná verze AGS_A1200 má 8 disků, takže pro NanoMig se nejspíš nehodí (neověřeno).
6. USB hub s klávesnicí, myší a gamepady přes OTG redukci do Pica. F12 otevře menu:
   Chipset AGA, Kickstart 3.1, Chip 2MB, Slow 1.5MB, Fast 4MB (víc ne), pak vybrat `.hdf`, uložit, reset.

## Kontrola Kickstartů (`sha1sum roms/kickstart/*`)
- 3.1 rev 40.68 A1200, 512 kB: `e21545723fe8374e91342617604f1b3d703094f1`
- 1.3 rev 34.5 A500, 256 kB: `891e9a547772fe0c6c19b610baf8bc4ea7fcb785`

ROM z Amiga Forever musí být dešifrované, zašifrované nefungují.

## Pico firmware
- `..._microUSB-OTG.uf2`: sestaveno z oficiálního zdrojáku v1.4.38 (TinyUSB 0.21.0) s jednou změnou,
  viz `microUSB-OTG.patch`. USB jde přes microUSB konektor Pica. Na hardwaru zatím nevyzkoušeno.
- `..._official-GP2GP3.uf2`: oficiální soubor. Čeká USB zásuvku připájenou na GP2/GP3, přes konektor Pica nefunguje.

# C64 na stejném hardwaru (C64Nano v2.9.14)

Zapojení, Pico i jeho firmware zůstávají. Mění se jen jádro v Tangu: `./tang.sh c64`, zpět `./tang.sh core`.
Když v Tangu běží C64, při připojování k PC **držet S2** (jinak hrozí poškození uložených ROM disketovky).
ROM Amigy a C64 mají ve flash paměti vlastní místo a nepřepisují se.

## Hry
Formáty: `.prg` (program), `.crt` (cartridge), `.d64` (disketa), `.tap` (kazeta, pomalé, chce CBM Kernal).
Zkopírovat na microSD do složky `C64` a vybrat přes F12.
Disketa: `LOAD"*",8,1` a potom `RUN`.

## ROM disketovky (jen pro `.d64`), složka `roms/c1541/`
- Dolphin DOS 2: `2dosa_c.bin`, 32 kB, pak `./tang.sh dos-dolphin`
- CBM DOS 2.6: přejmenovat na `dos1541.bin`, 16 kB, pak `./tang.sh dos-cbm`; v menu zvolit CBM DOS

Odkazy: https://github.com/MiSTle-Dev/C64Nano/blob/main/INSTALLATION_WINDOWS.md

## Stažené hry s otevřenou licencí (`hry/c64/`)
| Hra | Licence | Zdroj |
|---|---|---|
| T-Rex 64 | MIT | github.com/maciejmalecki/trex64 |
| C-Rex Offline | GPL-3.0 | github.com/wertstahl/C-Rex-Offline-C64 |
| Wild Snake Boa | MIT | github.com/tstamborski/Wild-Boa-Snake |
| Tiny Bubbles | GPL-3.0 | github.com/SPixs/TinyBubbles |
| LilyLander (beta 2) | GPL-3.0 | github.com/burnsauce/lilylander |
| The Uni Games | Apache-2.0 | github.com/ricardoquesada/c64-the-uni-games |
| Retaliate CE | MIT | github.com/lvcabral/retaliate64 |

Uni Games a Retaliate mají víc souborů, takže jen jako `.d64`.

## A500 (volitelně)
- AGS Basic už obsahuje WHDLoad verze většiny her pro A500, takže běží i v režimu A1200.
- Pro hry z disket (`.adf`), které s A1200 zlobí: `./tang.sh core-a500` (přesný 68000, OCS/ECS, bez AGA) a v OSD Kickstart 1.3 a disketa DF0. Zpět: `./tang.sh core`.
- AGS Mini (A500 Mini) se pro Tang nehodí: 13 disků, 47 GB, konfigurace pro Amiberry.
