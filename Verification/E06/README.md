# A4000D E06

**PL.** Raport ERC dotyczy schematu. Raport DRC dotyczy fizycznych ścieżek w pliku PCB. Liczbę otwartych połączeń podaje tablica `unconnected_items`. Program `check_connectivity.py` eksportuje aktualną listę połączeń, porównuje schemat z nazwami sieci na padach oraz sprawdza 87 przypisań sygnałów użytkownika i liczbę warstw. Przypisanie prawidłowej nazwy sieci do padu nie domyka przerwy w miedzi.

**EN.** ERC covers the schematic and DRC covers the physical PCB. The `unconnected_items` array lists open connections. Run `check_connectivity.py` with KiCad's Python to compare schematic and PCB pad assignments and check the 87 user signals against the Quartus project and the board's copper layer count. Use DRC to check whether the copper connects the pads.

[FPGA PL/EN](../../FPGA/Quartus/card_e06) · [Testy / Simulations](../../FPGA/Quartus/card_e06/sim)


| Kontrola / Check | E06 |
|---|---|
| Liczba warstw / Copper layers | 4 |
| Przerwy / Unconnected items | 0 |
| DRC / ERC | 0 / 0 |
| Przypisane pady / Assigned pads | 604 |
| Sygnały PCB–Quartus / User pin locations | 87 |
| Wiercenia / Drill hits | 539 PTH, 2 NPTH |
| Największa różnica długości w parze TMDS na F.Cu / Largest in-pair main-path mismatch | 0.2071 mm |
| Symulacja / Simulation | PAL, PAL HiRes Interlace, SDRAM |
| Quartus fitter / TimeQuest / SOF / POF | Do wykonania / Pending |
| Test elektryczny z Amigą / Powered A4000D test | Do wykonania / Pending |

PL. 100 Ω jest wartością docelową impedancji różnicowej dla par TMDS. Pomiar długości ścieżek nie zastępuje potwierdzenia impedancji stosu producenta. Testy PAL stosują model sygnałów z Amigi i pamięci SDRAM. Na sprzęcie sprawdzić okno próbkowania C28D, polaryzację i położenie aktywnego obrazu, kolejność pól, temperaturę regulatora i stabilność odczytu pamięci.

EN. The TMDS differential impedance target is 100 Ω. Copper length measurements and fabricator impedance confirmation are separate checks. The PAL tests use simulated Amiga inputs and an SDRAM model. During bring-up verify the C28D sampling window, blanking polarity and active window, field order, regulator temperature and SDRAM read margin.
