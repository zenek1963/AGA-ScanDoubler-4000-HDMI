# RetroZen AGA ScanDoubler 4000 HDMI

**Amiga 4000 Desktop Rev.B · ALFA 1.0 · E04**

**Prototyp w opracowaniu / Prototype in development**

## Polski

Samodzielna karta do slotu Video 36 + 54 na płycie córce A4000D. Obraz AGA ma trafić przez MAX 10 i nadajnik TFP410 do gniazda HDMI typu A na tylnym śledziu. Dla Workbencha w HiRes Interlace projekt przewiduje pamięć SDRAM 8 MiB i składanie obrazu z dwóch pól. HDMI w tej wersji służy do przesyłania obrazu.

| Część | Co można sprawdzić w E04 |
|---|---|
| Mechanika M02 | Od prawej ścianki języka J1 do głównej krawędzi PCB przy śledziu jest 32,00 mm. Rozstaw H1–H2 wynosi 87,10 mm. Do przymiarki służą PDF 1:1, złożenie STEP i dwa pliki STL. |
| Wyjście HDMI | Cztery pary TMDS łączą U3 z J3 na F.Cu, nad polem masy na L2. Każda z ośmiu ścieżek ma 17,379 mm między środkami padów. Ścieżki sygnałowe prowadzone są prosto i pod 45°, bez przelotek. |
| U2 | MT48LC4M16A2P-75:G, SDRAM 8 MiB, TSOP-II-54. Siedem kondensatorów 100 nF przy pinach VDD/VDDQ. Lokalna szyna 3,3 V na L3 i masa na L2. Do podłączenia pozostaje 38 sygnałów MAX 10 i źródło zasilania. |
| Pamięć pola | Symulacja sprawdza rozmieszczenie 720 × 576 pikseli RGB888, zapis obu pól oraz zmianę strony pamięci na granicy wyświetlanej klatki. Obejmuje również zachowanie przy przerwanym polu. |
| Uruchomienie | Schemat całej karty, kontroler SDRAM, integracja MAX 10 i próba obrazu na rzeczywistej Amidze są przed nami. |

![Pary TMDS na PCB / PCB TMDS routing](Dokumentacja/TMDS_E03.svg)

**Dla testerów.** Przy odłączonym zasilaniu sprawdź osadzenie obu języków, ucho śledzia i pełne wsunięcie wtyku HDMI. Wydrukuj A4 poziomo w skali 100% i zmierz odcinki kontrolne 100 mm oraz 50 mm. Szczegóły i rysunki są w dokumentacji. [Przymiarka 1:1](Dokumentacja/RetroZen_A4000D_HDMI_M02_1do1.pdf) · [Mechanika M02](Mechanika_M02_PL_EN.md)

W E04 KiCad DRC zgłasza 0 naruszeń geometrii i 0 brakujących połączeń wśród przypisanych sieci. ERC zgłasza 229 pozycji w częściowym schemacie, w tym 124 niepodłączone piny, 62 wejścia bez sterowania, 38 etykiet na pojedynczych pinach i 5 pinów zasilania bez źródła. Impedancja par wymaga potwierdzenia dla stosu warstw wybranego z producentem PCB. Status produkcyjny pozostaje otwarty. [Wynik DRC i pomiary](Verification/geometry_E04.json) · [Wynik ERC](Verification/ERC_E04.json)

## English

This standalone board fits the A4000 Desktop Rev.B video-slot form factor. The intended signal path carries native AGA video through a MAX 10 FPGA and a TFP410 transmitter to a rear-panel HDMI Type A receptacle. The design reserves 8 MiB of SDRAM so that a progressive output frame can contain both fields of an interlaced Workbench screen. This revision targets video only.

The four TMDS pairs run on the top layer above the L2 ground plane. All eight signals have 17.379 mm of pad-centre to pad-centre copper and use zero signal vias. The FPGA simulation exercises paired-field handover, aborted fields and the packed RGB888 addresses of two 720 × 576 frame buffers. Board integration, memory-interface timing, electrical protection and testing on an Amiga remain open. The partial board passes its geometry/connectivity checks. The incomplete schematic reports 229 ERC items. U2 now has a verified 54-pin SDRAM footprint, seven 100 nF bypass capacitors and local 3.3 V copper. The 38 SDRAM signals currently end at U2. The FPGA connections and the regulator are pending.

**For testers.** Print the template at actual size on landscape A4. Measure its 100 mm and 50 mm reference bars. With the Amiga disconnected from power, check both tongues, the 32.00 mm distance from the J1 tongue to the main bracket-side PCB edge, the bracket screw position and cable fit. [Fit template](Dokumentacja/RetroZen_A4000D_HDMI_M02_1do1.pdf) · [STEP assembly](Mechanika/RetroZen_A4000D_HDMI_M02.step)

## Widoki 3D / 3D views

| Góra · strona elementów / Top · component side | Dół · strona lutowania / Bottom · solder side |
|:---:|:---:|
| [![Góra PCB, śledź po prawej / Top, bracket on the right](Dokumentacja/3D/RetroZen_A4000D_HDMI_E04_top.png)](Dokumentacja/3D/RetroZen_A4000D_HDMI_E04_top.png) | [![Spód PCB, śledź po lewej / Bottom, bracket on the left](Dokumentacja/3D/RetroZen_A4000D_HDMI_E04_bottom.png)](Dokumentacja/3D/RetroZen_A4000D_HDMI_E04_bottom.png) |

**PL.** Oba widoki pochodzą z PCB E04. Na górze widać U2 z C1–C7, nadajnik U3 i gniazdo HDMI J3 w oknie śledzia M02. Od spodu widać obie łapki mocujące i styki slotu Video. W tej rewizji U1 (MAX 10) ma dopiero zarezerwowane miejsce. Wydanie gotowej płytki ma zawierać oba PNG wygenerowane z zatwierdzonego PCB. [Odtworzenie widoków](Dokumentacja/3D/README.md)

**EN.** Both views come from the E04 PCB. The top shows U2 with C1–C7, transmitter U3 and HDMI connector J3 in the M02 bracket opening. The underside shows both mounting tabs and the video-slot fingers. E04 reserves space for the MAX 10 (U1). The finished board release will include both PNGs rendered from the approved PCB. [Reproducing the views](Dokumentacja/3D/README.md)

## Pliki / Files

- [KiCad PCB E04](KiCad/RetroZen_A4000D_HDMI_E04.kicad_pcb) · [Schemat TMDS i SDRAM / TMDS and SDRAM schematic](Elektronika/HDMI_TMDS.kicad_sch) · [PDF](Elektronika/HDMI_TMDS.pdf)
- [Modele mechaniczne / Mechanical models](Mechanika) · [Podgląd złożenia / Assembly view](Dokumentacja/Zlozenie_M02.png)
- [U2 · dobór pamięci / memory selection](Elektronika/SDRAM.md) · [Pinout CSV](Elektronika/U2_pinout.csv)
- [Logika i symulacja / RTL and simulation](FPGA) · [Kontrole PCB / PCB checks](Verification)

Projekt i dokumentację przygotowano dla RetroZen przy współpracy z AI. / Developed for RetroZen with AI assistance.
