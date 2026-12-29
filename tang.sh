#!/usr/bin/env bash
# Flashovani Tang Nano 20K (NanoMig). Pouziti: ./tang.sh <prikaz>
#   detect    jen overi, ze PC desku vidi (nic nezapisuje)
#   core      nahraje jadro NanoMig AGA v0.22
#   core-a500 NanoMig jen pro A500 (presny 68000, bez AGA), Kickstart 1.3
#   diagrom   nahraje DiagROM do slotu Kickstart 3.1 (test bez Kickstartu)
#   kick31    roms/kickstart/kick31.rom  -> slot 3.1 (prepise DiagROM)
#   kick13    roms/kickstart/kick13.rom  -> slot 1.3
#   kick32    roms/kickstart/kick32.rom  -> slot 3.2
#   c64       nahraje jadro C64Nano v2.9.14 (zpet na Amigu: core)
#   c64-ez    C64Nano s ukladanim EasyFlash her (jen jeden SID)
#   dos-dolphin  roms/c1541/2dosa_c.bin  -> Dolphin DOS 2 (32 kB)
#   dos-cbm      roms/c1541/dos1541.bin  -> CBM DOS 2.6 (16 kB)
# Kdyz v Tangu bezi C64, drz pri pripojovani k PC tlacitko S2.
set -euo pipefail
P="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LOADER="$P/tools/oss/oss-cad-suite/bin/openFPGALoader"
K="$P/roms/kickstart"

run() { echo "+ openFPGALoader -b tangnano20k $*"; "$LOADER" -b tangnano20k "$@"; }

size_of() {
  [ -f "$1" ] || { echo "Chybi soubor: $1" >&2; exit 1; }
  stat -c %s "$1"
}

rom() { # soubor offset velikost
  local s; s=$(size_of "$1")
  [ "$s" = "$3" ] || { echo "$1 ma $s B, cekam $3 B (spatna nebo sifrovana ROM?)" >&2; exit 1; }
  run --external-flash -o "$2" "$1"
}
rom512() { rom "$1" "$2" 524288; }

case "${1:-}" in
  detect)  run --detect ;;
  core)    run -f "$P/firmware/tang/nanomig_tang_nano20k_aga_v0.22.fs" ;;
  core-a500) run -f "$P/firmware/tang/nanomig_tang_nano20k_v0.22.fs" ;;
  diagrom) run --external-flash -o 0x400000 "$P/roms/diagrom/DiagROMV2/diagrom.rom" ;;
  kick31)  rom512 "$K/kick31.rom" 0x400000 ;;
  kick32)  rom512 "$K/kick32.rom" 0x780000 ;;
  c64)     run -f "$P/firmware/tang/c64nano_v2.9.14.fs" ;;
  c64-ez)  run -f "$P/firmware/tang/c64nano_ezflash_v2.9.14.fs" ;;
  dos-dolphin) rom "$P/roms/c1541/2dosa_c.bin" 0x200000 32768 ;;
  dos-cbm)     rom "$P/roms/c1541/dos1541.bin" 0x20C000 16384 ;;
  kick13)
    case "$(size_of "$K/kick13.rom")" in
      262144) run --external-flash -o 0x700000 "$K/kick13.rom"
              run --external-flash -o 0x740000 "$K/kick13.rom" ;;
      524288) run --external-flash -o 0x700000 "$K/kick13.rom" ;;
      *) echo "kick13.rom ma neocekavanou velikost (cekam 256 nebo 512 kB)" >&2; exit 1 ;;
    esac ;;
  *) sed -n '2,14p' "${BASH_SOURCE[0]}" | sed 's/^# \{0,1\}//'; exit 1 ;;
esac
