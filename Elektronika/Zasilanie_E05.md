# E05 · MAX 10, SDRAM, 3,3 V

| Element | Funkcja / Function |
|---|---|
| J1.6, J1.8, J1.35 | +5 V Video Slot → U4.1 |
| U4 | Microchip MCP1826S-3302E/EB, DDPAK-3. Pin 1 VIN, 2/tab GND, 3 VOUT. C40/C41 10 µF X7R, 1206, ≥10 V. |
| U1 | 10M08SAE144C8G. 144 leads + 5 × 5 mm ground pad. 22 VCC_ONE/VCCIO pins on V3V3, 6 VCCA pins after FB1; 100 nF per supply pin (C8–C35). |
| U2 | MT48LC4M16A2P-75:G, 8 MiB. 16 DQ, 12 address, 2 bank address, 2 DQM, CLK, CKE, CS#, RAS#, CAS#, WE#. |
| R1 | 22 Ω series termination between U1.33 (PLL_L_CLKOUTp) and U2.38 (CLK). Initial population pending a scope measurement. |
| FB1–FB4 | BLM21PG221SN1D. U1 VCCA, U3 DVDD, TVDD, PVDD. |
| U3 | Each supply domain has a 22 µF/10 V B-case tantalum (C52–C54). C44–C51 are 10 nF: one per DVDD/TVDD pin, three on PVDD. |
| TP1 / TP2 / TP3 / TP4 | +5 V Video Slot / main +3.3 V / digital GND / filtered FPGA VCCA |

## Polski

Wariant jednozasilaniowy MAX 10 wytwarza napięcie rdzenia wewnętrznie. Wszystkie użyte banki I/O pracują przy 3,3 V. FB1 zasila sześć pinów analogowych z tej samej szyny. Przetwornik ADC jest wyłączony, ANAIN1 i REFGND są połączone z masą, a ADC_VREF jest otwarty. Piny JTAG pozostają dostępne do dalszej integracji. Rezystory ustalają stan JTAGEN, nCONFIG, nSTATUS, CONF_DONE i CONFIG_SEL. QSF obejmuje tylko interfejs SDRAM. Banki, funkcje i numery padów pochodzą z tabeli Altery dla **10M08SA, E144**.

Zastosowano liniowy regulator 1 A. Pole miedzi i przelotki przy polu termicznym DDPAK połączonym z masą odprowadzają ciepło. Dla wejścia 5,0 V i poboru 0,50 A regulator rozprasza około **0,85 W**. Przy 5,25 V i 0,60 A będzie to około **1,17 W**. To przykłady obliczeniowe. Obciążenie z gotowym wsadem, zapas cieplny w zamkniętym A4000D oraz budżet prądowy całego slotu wymagają pomiaru. Commodore podaje 1 A dla głównego +5 V Video Slotu. Trzy połączone styki korzystają ze wspólnego budżetu.

**Pomiary prototypu.** Pierwsze zasilanie wykonaj z jednego źródła z ograniczeniem prądu, na stole, z kartą wyjętą z Amigi. Mierz napięcie wejściowe na TP1, wyjście na TP2 i napięcie za FB1 na TP4 względem TP3. Oscyloskopem sprawdź narastanie obu szyn oraz spadki i tętnienia przy zapisie i odczycie SDRAM. Dla zasilania MAX 10 zaprojektowanego na 3,3 V zakres ±5% to 3,135–3,465 V. Sprawdź temperaturę U4 po ustaleniu cieplnym w docelowej obudowie. Dla pamięci wykonaj test wszystkich linii danych i adresów obu stron bufora, a następnie równoczesny zapis i odczyt obrazu. Częstotliwość pracy i czasy setup/hold wymagają zamknięcia w Quartusie z gotowym kontrolerem i zegarami.

## English

The single-supply MAX 10 regulates its core internally. The I/O banks use 3.3 V. All six VCCA pins share the filtered branch behind FB1. With the ADC unused, ANAIN1 and REFGND are grounded and ADC_VREF is left open. The dedicated JTAG pins are reserved. External resistors bias JTAGEN, nCONFIG, nSTATUS, CONF_DONE and CONFIG_SEL. The QSF covers the SDRAM interface. Bank, pin and clock-function assignments use Altera's **10M08SA E144** table.

The 1 A LDO has a grounded thermal tab, copper on both outer layers and thermal vias. At 5.0 V input and 0.50 A output the estimated dissipation is **0.85 W**. At 5.25 V and 0.60 A it is **1.17 W**. Actual load and thermal headroom depend on the bitstream and chassis. Commodore specifies 1 A on the main video-slot +5 V supply. The three connected contacts share that budget.

**Prototype checks.** Start on the bench with the board out of the Amiga and a single current-limited source. Measure TP1 at the input, TP2 at the output and TP4 downstream of FB1, referenced to TP3. Scope startup, ripple and dips under simultaneous memory reads and writes. The MAX 10's ±5% range about 3.3 V is 3.135–3.465 V. Verify the steady-state U4 temperature in the intended chassis. Exercise all address and data lines across both frame pages and test simultaneous capture and display. Operating frequency and setup/hold margins require a Quartus fit and timing analysis with the actual controller and clocks.

## Dokumentacja / References

- [Altera 10M08SA · package pin tables, E144 pp. 1–2](https://cdrdv2-public.intel.com/748644/10m08sa.pdf)
- [Altera EQFP-144 · 04R-00476](https://www.physics.utoronto.ca/~astummer/Archives/2016%20Nyquie%20Plus/Docs/Max10%20Altera%2C%20EQFP-144%20package.pdf)
- [Altera MAX 10 · single-supply pin connections](https://docs.altera.com/r/docs/683232/current/max-10-fpga-device-family-pin-connection-guidelines/max-10-single-supply-fpga)
- [Microchip MCP1826/MCP1826S · lead identification and thermal design](https://ww1.microchip.com/downloads/en/DeviceDoc/22057B.pdf)
- [Texas Instruments TFP410 · section 7.3, supply domains and bypass](https://www.ti.com/lit/ds/symlink/tfp410.pdf)
- [Commodore A4000 User's Guide · Appendix B, video slot](https://www.retromaniek.pl/wp-content/uploads/2019/04/Commodore-Amiga-4000-User-Guide.pdf#page=95)
