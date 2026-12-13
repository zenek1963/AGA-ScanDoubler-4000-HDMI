# Weryfikacja E05 / E05 verification

Odtworzenie kontroli wymaga KiCada 10 z bibliotekami standardowymi oraz Pythona z modułem pcbnew. Uruchom z tego katalogu:

```sh
/usr/bin/python3 check_e05.py
```

Skrypt porównuje schemat i PCB ze sprawdzoną tabelą wszystkich 54 pinów U2. Sprawdza też siedem kondensatorów, lokalne przelotki zasilania i wypełnienia pól na L2/L3.

The check compares all 54 memory pins against the reference table and checks the bypass paths to the local supply and ground planes. The check re-exports the live schematic netlist, refills zones for DRC and checks every TMDS trace against both end pads. It measures copper length within each pair, checks segment angles and samples ground coverage directly beneath each signal centreline at spacings of at most 0.1 mm. The target differential impedance of 100 Ω requires a confirmed stackup and electrical validation. Nominal trace width is 0.20 mm and coupled edge spacing is 0.22 mm. Pad fan-out spacing varies.

Geometry checks cover the nets assigned in the current PCB. The ERC count describes the incomplete schematic. Mechanical measurements in M02 are nominal CAD results. The owner confirmed the M02 fit in his A4000D, including both slot tongues, the bracket screw and HDMI plug access. Electrical performance on hardware remains to be tested.

Źródła / References:

- TI TFP410, pin functions and interface description. https://www.ti.com/lit/ds/symlink/tfp410.pdf
- Commodore A4000 Hardware Developer Notes rev. 1.11, printed pages 103–104. https://amiga.net.au/files/Tech_Amiga/Commodore_A4000-A3000_Hardware_Developer_Notes_v1.11_ocr.pdf#page=116
- ISSI IS42S16400N SDR SDRAM. https://www.issi.com/WW/pdf/42-45S16400N.pdf

E05 porównuje także wszystkie nazwane sieci schematu i PCB, 38 przypisań QSF i obie strony R1. Raport podaje sumę długości ścieżek i liczbę przelotek każdego sygnału SDRAM. Długość zegara obejmuje oba odcinki miedzi przy R1.

E05 also checks every named net against the schematic and the 38 SDRAM pin assignments against the QSF. Routed lengths omit vertical via barrels and the resistor body. Individual signal lengths are in [geometry_E05.json](geometry_E05.json).
