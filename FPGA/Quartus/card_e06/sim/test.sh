#!/usr/bin/env bash
set -eu
cd -- "$(dirname -- "$0")/.."
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
iverilog -g2012 -s tb_sdram_stream -o "$tmp/ram" sim/tb_sdram_stream.sv rtl/sdram_stream.sv
vvp "$tmp/ram"
verilator --binary --timing -Wno-fatal --top-module tb_card --Mdir "$tmp/obj" \
    sim/{clock_108_model,mt48_model,tb_card}.sv \
    rtl/{scandoubler,aga_capture,frame_store,sdram_stream,video_576p}.sv
"$tmp/obj/Vtb_card" +lace=0
"$tmp/obj/Vtb_card" +lace=1
