# Engineering timing targets for the first native fit. Times are ns.
create_clock -name OSC27 -period 37.037 [get_ports clk_27m]
create_clock -name C28D -period 35.20 [get_ports aga_c28d]
derive_pll_clocks
# clk[0] drives the logic. clk[1] drives the SDRAM clock output.
# derive_pll_clocks names each generated clock after its post-fit PLL pin.
# Resolve that actual hierarchical name. Fail visibly if the implementation differs.
proc card_pll_pin {index} {
    set pattern [format {\|clk\[%d\]$} $index]
    set matches {}
    foreach_in_collection clk [get_clocks *] {
        set name [get_clock_info -name $clk]
        if {[regexp -nocase {pll} $name] && [regexp $pattern $name]} {
            lappend matches $name
        }
    }
    if {[llength $matches] != 1} {
        error "E06: expected one derived PLL clock for output $index. Inspect Report Clocks."
    }
    set pins [get_pins [lindex $matches 0]]
    if {[get_collection_size $pins] != 1} {
        error "E06: cannot resolve physical source pin for PLL output $index."
    }
    return $pins
}
set sys_pll [card_pll_pin 0]
set ram_pll [card_pll_pin 1]
create_generated_clock -name SDRAM_FWD -source $ram_pll -divide_by 1 [get_ports sdram_clk]
# TX clock rises on phase 1, falls on phase 3. Both transitions use a rising system edge.
create_generated_clock -name TX_FWD -source $sys_pll -edges {3 7 11} [get_ports tx_clk]
derive_clock_uncertainty
# Micron 64 Mb SDR SDRAM, -75 CL3; includes an initial board skew allowance.
set ram_out [get_ports {sdram_a[*] sdram_ba[*] sdram_dqm[*] sdram_cke sdram_we_n sdram_ras_n sdram_cas_n sdram_cs_n sdram_dq[*]}]
set_output_delay -clock SDRAM_FWD -max 2.0 $ram_out
set_output_delay -clock SDRAM_FWD -min -1.3 $ram_out
set_input_delay -clock SDRAM_FWD -max 6.4 [get_ports {sdram_dq[*]}]
set_input_delay -clock SDRAM_FWD -min 1.0 [get_ports {sdram_dq[*]}]
# TFP410 dual-edge high-swing mode. Allow 2 ns for setup/hold including PCB allowance.
set tx_out [get_ports {tx_d[*] tx_de tx_hs tx_vs}]
set_output_delay -clock TX_FWD -max 2.0 $tx_out
set_output_delay -clock TX_FWD -min -2.0 $tx_out
set_output_delay -clock TX_FWD -clock_fall -add_delay -max 2.0 $tx_out
set_output_delay -clock TX_FWD -clock_fall -add_delay -min -2.0 $tx_out
# Provisional SOURCE delays, relative to C28D rising. RTL samples the falling edge.
# Measure the real slot/buffer window at U1 and replace these estimates before sign-off.
set aga_bus [get_ports {aga_rgb[*] aga_hs_n aga_vs_n aga_blank}]
set_input_delay -clock C28D -max 10.0 $aga_bus
set_input_delay -clock C28D -min 0.0 $aga_bus
# Independent clock domains use Gray pointers. Bound the path to the FIRST receiving
# stage rather than declaring the entire capture/processing clock pair false.
set_max_delay 8.5 -from [get_registers {*|wr_gray[*]}] -to [get_registers {*|wr_meta[*]}]
set_max_delay 8.5 -from [get_registers {*|rd_gray[*]}] -to [get_registers {*|rd_meta[*]}]
set_false_path -from [get_ports hpd] -to [get_registers {plug[0]}]
