# RetroZen AGA ScanDoubler 4000 HDMI

## E06 · Integracja karty / Board integration

**PL.** Cztery warstwy, MAX 10, SDRAM, bufory AGA, nadajnik TFP410, zabezpieczenie HDMI i złącze programowania. Właściciel sprawdził obie części złącza krawędziowego, śrubę śledzia i dostęp wtyku HDMI z szablonem M02 w swojej A4000D. Symulacja na modelu pamięci odtworzyła 414 720 aktywnych pikseli w każdym z dwóch testów PAL. Schemat przeszedł ERC. PCB jest w trakcie trasowania. Zamówienie prototypu wymaga domknięcia PCB, sprawdzenia czasów po rozmieszczeniu w Quartusie i zatwierdzenia pakietu produkcyjnego.

**EN.** Four-layer MAX 10 card with SDRAM, AGA buffers, TFP410 transmitter, HDMI protection and JTAG. The owner fitted both edge-connector tongues, the bracket screw and HDMI plug clearance with the M02 template in an A4000D. The memory-model simulation checked 414,720 active pixels in each of two PAL tests. The schematic passed ERC. Board routing is in progress. Board closure, post-fit timing review and approved fabrication outputs are pending.

[PCB E06](KiCad/RetroZen_A4000D_HDMI_E06.kicad_pcb) · [Schemat / Schematic](Elektronika/HDMI_TMDS.pdf) · [Projekt Quartus i instrukcja PL/EN / Project and build guide](FPGA/Quartus/card_e06) · [Raporty / Reports](Verification/E06)

## E05 · Archiwum / Archive

**Amiga 4000 Desktop Rev.B · ALFA 1.0 · E05**

**Prototyp w opracowaniu / Prototype in development**

[Gerbery i wiercenia E05 do podglądu / E05 Gerber and drill files for review](Fabrication)

## Polski

Samodzielna karta do slotu Video 36 + 54 na płycie córce A4000D. Obraz AGA ma trafić przez MAX 10 i nadajnik TFP410 do gniazda HDMI typu A na tylnym śledziu. Dla Workbencha w HiRes Interlace projekt przewiduje pamięć SDRAM 8 MiB i składanie obrazu z dwóch pól. HDMI w tej wersji służy do przesyłania obrazu.

| Część | Co można sprawdzić w E05 |
|---|---|
| Mechanika M02 | Od prawej ścianki języka J1 do głównej krawędzi PCB przy śledziu jest 32,00 mm. Rozstaw H1–H2 wynosi 87,10 mm. Do przymiarki służą PDF 1:1, złożenie STEP i dwa pliki STL. |
| Wyjście HDMI | Cztery pary TMDS łączą U3 z J3 na F.Cu, nad polem masy na L2. Każda z ośmiu ścieżek ma 17,379 mm między środkami padów. Ścieżki sygnałowe prowadzone są prosto i pod 45°, bez przelotek. |
| MAX 10 i pamięć | U1 10M08SAE144C8G współpracuje w projekcie z U2 MT48LC4M16A2P-75:G (8 MiB). Wszystkie 38 linii SDRAM poprowadzono na PCB i przypisano w QSF. Na zegarze jest rezystor szeregowy 22 Ω. |
| Zasilanie | J1.6, J1.8 i J1.35 zasilają regulator liniowy MCP1826S-3302E/EB. Szyna 3,3 V zasila U1, U2 i U3. FB1–FB4 filtrują VCCA FPGA oraz DVDD, TVDD i PVDD nadajnika. |
| Pamięć pola | Symulacja sprawdza rozmieszczenie 720 × 576 pikseli RGB888, zapis obu pól oraz zmianę strony pamięci na granicy wyświetlanej klatki. Obejmuje również zachowanie przy przerwanym polu. |
| Uruchomienie | Schemat całej karty, kontroler SDRAM, integracja MAX 10 i próba obrazu na rzeczywistej Amidze są przed nami. |

![Pary TMDS na PCB / PCB TMDS routing](Dokumentacja/TMDS_E03.svg)

**Dla testerów.** Przy odłączonym zasilaniu sprawdź osadzenie obu języków, ucho śledzia i pełne wsunięcie wtyku HDMI. Wydrukuj A4 poziomo w skali 100% i zmierz odcinki kontrolne 100 mm oraz 50 mm. Szczegóły i rysunki są w dokumentacji. [Przymiarka 1:1](Dokumentacja/RetroZen_A4000D_HDMI_M02_1do1.pdf) · [Mechanika M02](Mechanika_M02_PL_EN.md)

W E05 KiCad DRC zgłasza 0 naruszeń geometrii i 0 brakujących połączeń wśród przypisanych sieci. ERC częściowego schematu zgłasza 217 pozycji: 176 niepodłączonych pinów, 40 wejść bez sterowania i jeden pin zasilania bez źródła (J3.18, HDMI +5 V). Wszystkie nazwane sieci porównano między schematem a PCB. Do integracji pozostają m.in. wejścia AGA, równoległy tor wideo do TFP410 oraz obsługa HDMI i programowania. Impedancja par wymaga potwierdzenia dla stosu warstw wybranego z producentem PCB. Status produkcyjny pozostaje otwarty. [Wynik DRC i długości tras](Verification/geometry_E05.json) · [Wynik ERC](Verification/ERC_E05.json)

## English

This standalone board fits the A4000 Desktop Rev.B video-slot form factor. The intended signal path carries native AGA video through a MAX 10 FPGA and a TFP410 transmitter to a rear-panel HDMI Type A receptacle. The design reserves 8 MiB of SDRAM so that a progressive output frame can contain both fields of an interlaced Workbench screen. This revision targets video only.

The four TMDS pairs run on the top layer above the L2 ground plane. All eight signals have 17.379 mm of pad-centre to pad-centre copper and use zero signal vias. The FPGA simulation exercises paired-field handover, aborted fields and the packed RGB888 addresses of two 720 × 576 frame buffers. Board integration, memory-interface timing, electrical protection and testing on an Amiga remain open. The partial board passes its geometry/connectivity checks. The partial schematic reports 217 ERC items: 176 unconnected pins, 40 undriven inputs and the HDMI +5 V input at J3.18. All 38 SDRAM interface signals are routed and listed in the matching QSF. A Microchip MCP1826S-3302E/EB LDO supplies the FPGA, SDRAM and TFP410 from the video slot. Four filtered branches supply FPGA VCCA and the three transmitter domains. The AGA input, parallel video output, HDMI interface and programming connections still require integration.

**For testers.** Print the template at actual size on landscape A4. Measure its 100 mm and 50 mm reference bars. With the Amiga disconnected from power, check both tongues, the 32.00 mm distance from the J1 tongue to the main bracket-side PCB edge, the bracket screw position and cable fit. [Fit template](Dokumentacja/RetroZen_A4000D_HDMI_M02_1do1.pdf) · [STEP assembly](Mechanika/RetroZen_A4000D_HDMI_M02.step)

## Widoki 3D / 3D views

| Góra · strona elementów / Top · component side | Dół · strona lutowania / Bottom · solder side |
|:---:|:---:|
| [![Góra PCB, śledź po prawej / Top, bracket on the right](Dokumentacja/3D/RetroZen_A4000D_HDMI_E05_top.png)](Dokumentacja/3D/RetroZen_A4000D_HDMI_E05_top.png) | [![Spód PCB, śledź po lewej / Bottom, bracket on the left](Dokumentacja/3D/RetroZen_A4000D_HDMI_E05_bottom.png)](Dokumentacja/3D/RetroZen_A4000D_HDMI_E05_bottom.png) |

**PL.** Oba widoki pochodzą z PCB E05. Na górze widać MAX 10 (U1), pamięć U2, nadajnik U3, regulator U4 i gniazdo HDMI w śledziu M02. Na spodzie są kondensatory odsprzęgające FPGA i filtry zasilania nadajnika. Wydanie gotowej płytki ma zawierać oba PNG wygenerowane z zatwierdzonego PCB. [Odtworzenie widoków](Dokumentacja/3D/README.md)

**EN.** Both views come from the E05 PCB. The top shows the MAX 10 (U1), SDRAM U2, transmitter U3, regulator U4 and HDMI connector in the bracket. The underside shows the FPGA bypass capacitors and the transmitter supply filters. The finished board release will include both PNGs rendered from the approved PCB. [Reproducing the views](Dokumentacja/3D/README.md)

## Pliki / Files

- [KiCad PCB E05](KiCad/RetroZen_A4000D_HDMI_E05.kicad_pcb) · [Schemat TMDS i SDRAM / TMDS and SDRAM schematic](Elektronika/HDMI_TMDS.kicad_sch) · [PDF](Elektronika/HDMI_TMDS.pdf)
- [Modele mechaniczne / Mechanical models](Mechanika) · [Podgląd złożenia / Assembly view](Dokumentacja/Zlozenie_M02.png)
- [Zasilanie i pomiary / Power and bench checks](Elektronika/Zasilanie_E05.md) · [MAX 10 ↔ SDRAM (CSV)](Elektronika/SDRAM_MAX10_E05.csv) · [Quartus QSF](FPGA/sdram_e05.qsf)
- [U2 · dobór pamięci / memory selection](Elektronika/SDRAM.md) · [Pinout CSV](Elektronika/U2_pinout.csv)
- [Instrukcja dla Quartusa / Quartus guide](FPGA/Quartus/README.md) · [Logika i symulacja / RTL and simulation](FPGA) · [Kontrole PCB / PCB checks](Verification)

Projekt i dokumentację przygotowano dla RetroZen przy współpracy z AI. / Developed for RetroZen with AI assistance.
