# A4000D E06

**PL.** Raport ERC dotyczy schematu. Raport DRC dotyczy fizycznych ścieżek w pliku PCB. Liczbę otwartych połączeń podaje tablica `unconnected_items`. Program `check_connectivity.py` eksportuje aktualną listę połączeń, porównuje schemat z nazwami sieci na padach oraz sprawdza 87 przypisań sygnałów użytkownika i liczbę warstw. Przypisanie prawidłowej nazwy sieci do padu nie domyka przerwy w miedzi.

**EN.** ERC covers the schematic and DRC covers the physical PCB. The `unconnected_items` array lists open connections. Run `check_connectivity.py` with KiCad's Python to compare schematic and PCB pad assignments and check the 87 user signals against the Quartus project and the board's copper layer count. Use DRC to check whether the copper connects the pads.

[FPGA PL/EN](../../FPGA/Quartus/card_e06) · [Testy / Simulations](../../FPGA/Quartus/card_e06/sim)
