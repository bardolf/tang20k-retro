#!/usr/bin/env bash
# Prelozi hello.v -> hello.fs a nahraje ho do SRAM FPGA (docasne, flash se nemeni).
# Pouziti: ./build.sh        prelozit a nahrat do SRAM
#          ./build.sh build  jen prelozit
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"
B=../tools/oss/oss-cad-suite/bin
"$B/yosys" -q -p "read_verilog hello.v; synth_gowin -top top -json hello.json"
"$B/nextpnr-himbaechel" -q --json hello.json --write hello_pnr.json \
    --device GW2AR-LV18QN88C8/I7 --vopt family=GW2A-18C --vopt cst=hello.cst
"$B/gowin_pack" -d GW2A-18C -o hello.fs hello_pnr.json
echo "Prelozeno: hello.fs"
[ "${1:-}" = build ] && exit 0
"$B/openFPGALoader" -b tangnano20k -m hello.fs
