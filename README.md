# RetroZen AGA ScanDoubler 4000 HDMI

## A4000D Rev.B · ALFA 1.0 · E06

**PL.** Samodzielna karta do slotu Video 36 + 54 Amigi 4000 Desktop. MAX 10 przechwytuje obraz AGA, zapisuje pola w pamięci SDRAM i wysyła 720 × 576p50 przez TFP410 do gniazda HDMI na śledziu. Dla statycznego Workbencha w HiRes Interlace składa sąsiednie pola w pełną klatkę. Tryb z przeplotem i tryb bez przeplotu przeszły symulację 414 720 aktywnych pikseli każdy. Właściciel sprawdził oba języki M02, śrubę śledzia i dostęp wtyku HDMI w A4000D.

**Stan prototypu.** PCB jest wytrasowana na czterech warstwach. DRC i ERC zgłaszają zero naruszeń, a PCB ma zero otwartych połączeń. Zweryfikowano 604 przypisane pady, 87 sygnałów projektu Quartus, obrys CAM i wiercenia. Do zwolnienia zamówienia pozostaje kompilacja w Quartusie z analizą pinów i czasów oraz potwierdzenie stosu TMDS z wykonawcą. Próby elektryczne będą możliwe na zmontowanym prototypie.

**EN.** Standalone video-slot card for the Amiga 4000 Desktop with 36 + 54 contacts. A MAX 10 captures AGA video, buffers fields in SDRAM and sends 720 × 576p50 to the rear HDMI connector through a TFP410. It weaves adjacent fields for static HiRes Interlace Workbench screens. Both progressive and interlaced PAL passed a 414,720-active-pixel simulation. The owner checked both M02 tongues, the bracket screw and HDMI plug access in the A4000D.

**Prototype status.** Four-layer routing is complete. DRC and ERC report zero violations and the PCB has zero open connections. Checks cover 604 assigned pads, 87 Quartus signals, the CAM outline and drills. Native Quartus fit and timing review plus fabricator confirmation of the TMDS stackup are pending before ordering. Electrical bring-up requires an assembled card.

[PCB E06](KiCad/RetroZen_A4000D_HDMI_E06.kicad_pcb) · [Schemat / Schematic](Elektronika/HDMI_TMDS.pdf) · [Quartus PL/EN](FPGA/Quartus/card_e06) · [Gerbery, BOM, SMD / Fabrication](Fabrication/E06) · [Raporty / Reports](Verification/E06)

[3D góra / Top](Dokumentacja/3D/RetroZen_A4000D_HDMI_E06_top.png) · [3D dół / Bottom](Dokumentacja/3D/RetroZen_A4000D_HDMI_E06_bottom.png)

## E05 · Archiwum / Archive

[Pełna rewizja E05 z opisem i testami / Complete E05 revision with description and tests](https://github.com/zenek1963/AGA-ScanDoubler-4000-HDMI/tree/bfe4d5380ec04c681e739791adcc0e8b9ad1d3bb) · [Wydanie / Release E05](https://github.com/zenek1963/AGA-ScanDoubler-4000-HDMI/releases/tag/alfa-1.0-e05)

PL. Uruchamiaj testy E05 z plikami tej samej rewizji. EN. Run the E05 checks with the matching E05 sources.
Projekt i dokumentację przygotowano dla RetroZen przy współpracy z AI. / Developed for RetroZen with AI assistance.
