# A4000D HDMI ALFA 1.0 · E06

## Polski

Paczka CAM pochodzi z czterowarstwowej płytki E06 po kontroli DRC i ERC. Służy do sprawdzenia danych i wyceny prototypu. Zamówienie pozostaje wstrzymane do weryfikacji pinów i czasów rzeczywistym kompilatorem Quartus oraz uzgodnienia z wykonawcą stosu dla par TMDS.

* Laminat 1,6 mm. Warstwy od góry: F.Cu, In1.Cu (GND), In2.Cu (zasilanie i wybrane sygnały), B.Cu. Wszystkie przelotki są przelotowe. Nie ma ślepych ani zagrzebanych przelotek.
* W archiwum są cztery warstwy miedzi, dwie maski, dwa nadruki, dwie warstwy pasty, obrys i osobne pliki wierceń metalizowanych i niemetalizowanych. Współrzędne otworów i średnice sprawdzono względem PCB.
* Zamówić wykończenie do styków krawędziowych. W zapytaniu wyraźnie wskazać oba języki J1/J2 i uzgodnić obróbkę krawędzi z rysunkiem mechanicznym. Wykonawca powinien potwierdzić 100 Ω różnicowo dla TMDS na F.Cu nad In1.Cu w oferowanym stosie 1,6 mm.
* BOM pochodzi ze schematu. J1/J2 są częścią laminatu. Plik położeń zawiera elementy SMD w milimetrach w konwencji KiCad. Osobno sprawdzić w podglądzie montażowym położenia U1 (pole odsłonięte), U2, U3 i elementy spodnie. Złącze J4 jest przewlekane.
* Do U2 przewidziano 54-pinową pamięć SDRAM MT48LC4M16A2P-75:G. Układ MT4LC4M16R6TG-5 widoczny na zdjęciu ma 50 pinów i pracuje w protokole EDO.

## English

The CAM archive is generated from the four-layer E06 PCB following DRC and ERC. Use it for review and quotation. Hold the prototype order pending native Quartus pin/timing verification and fabricator confirmation of the TMDS stackup.

* Board thickness 1.6 mm. Copper order is F.Cu, In1.Cu (GND), In2.Cu (power and selected signals) and B.Cu. All vias are through holes.
* The archive contains four copper files, two solder masks, two silkscreens, two paste layers, the outline and separate plated and non-plated drills. Hole coordinates and diameters were compared with the board.
* Specify edge-contact finish on both J1 and J2 tongues and agree on edge machining using the mechanical drawing. Ask the manufacturer to confirm 100 Ω differential TMDS on F.Cu over In1.Cu for its proposed 1.6 mm stack.
* The BOM is a schematic export. J1/J2 are integral card-edge fingers. The SMD placement file uses KiCad millimetre coordinates. Check U1 exposed pad, U2, U3 and bottom assembly orientation in the assembler's placement preview. J4 is through-hole.
* Fit the specified 54-pin MT48LC4M16A2P-75:G SDRAM at U2. The photographed MT4LC4M16R6TG-5 is a 50-pin EDO device.

[PCB](../../KiCad/RetroZen_A4000D_HDMI_E06.kicad_pcb) · [CAM](RetroZen_A4000D_HDMI_E06_Gerber_Drill_REVIEW_ONLY.zip) · [BOM](BOM.csv) · [SMD](Placement_SMD_mm.csv) · [Quartus PL/EN](../../FPGA/Quartus/card_e06)
