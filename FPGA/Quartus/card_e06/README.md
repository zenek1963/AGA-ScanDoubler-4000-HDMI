# Scandoubler A4000D HDMI ALFA 1.0 · E06 · Quartus

## Polski

Projekt dla **10M08SAE144C8G**. Zawiera tor AGA RGB888, kontroler SDRAM, składanie pól HiRes Interlace i wyjście 720 × 576p50 przez TFP410. Test numeryczny obejmuje PAL i PAL z przeplotem. Wyjście pracuje w stałym trybie wideo bez audio i odczytu EDID. Próba montażowa M02 dotyczy mechaniki. Projekt E06 jest w opracowaniu.

1. Na Linuksie zainstaluj Quartus Prime Lite 19.1 z pakietem MAX 10. Instalator i plik `max10-19.1.0.670.qdz` umieść w jednym katalogu. Jeśli Quartus jest już zainstalowany, sprawdź w selektorze urządzeń, czy pojawia się 10M08SAE144C8G.
2. Rozpakuj projekt. Dodaj katalog instalacji `quartus/bin` do zmiennej PATH. Otwórz terminal w katalogu zawierającym `card_e06.qpf` i wykonaj `bash build.sh`. Skrypt używa także Python 3. W interfejsie graficznym otwórz plik QPF i wybierz **Processing → Start Compilation**.
3. Po kompilacji skrypt zapisze **card_e06_reports.zip**. Do sprawdzenia wystarczy to archiwum, również jeśli kompilacja przerwie się na błędzie. W GUI raporty znajdują się w katalogu `output_files`. Plik SOF po poprawnej asemblacji służy do ulotnego programowania przez JTAG. Przed zapisem flash trzeba zweryfikować konfigurację pamięci wewnętrznej i właściwy POF.
4. Przed próbą na sprzęcie sprawdź raport przypisań wszystkich 87 sygnałów użytkownika i banków VCCIO, zajętość PLL i pamięci, błędy syntezy/fittera oraz wyniki setup/hold we wszystkich analizowanych narożnikach. W TimeQuest sprawdź ignorowane ograniczenia, wygenerowane zegary, ścieżki bez ograniczeń, transfery między domenami i próbkę SDRAM. SDC zawiera wstępne budżety czasowe. Okno danych z gniazda AGA wymaga pomiaru na płytce. Kwalifikacja wymaga jeszcze rzeczywistej kompilacji i prób z Amigą.

## English

The target is **10M08SAE144C8G**. The design captures AGA RGB888, stores fields in SDRAM, weaves HiRes Interlace and sends fixed 720 × 576p50 video to the TFP410. The numerical tests exercise progressive PAL and interlaced PAL. Audio and EDID negotiation are outside this fixed video mode. M02 was mechanically fitted. E06 is under development.

1. Install Quartus Prime Lite 19.1 for Linux with MAX 10 support. Put the installer and `max10-19.1.0.670.qdz` in the same folder. If already installed, check the device selector for 10M08SAE144C8G.
2. Unpack this project, add your installation's `quartus/bin` to PATH, and run `bash build.sh` in the folder containing `card_e06.qpf`. The script also requires Python 3. For the GUI open the QPF and select **Processing → Start Compilation**.
3. Return **card_e06_reports.zip**, including after a failed build. For GUI builds use the reports under `output_files`. A successful assembler run produces the volatile JTAG SOF. Verify internal flash configuration and the corresponding POF before persistent programming.
4. Review the pin report for all 87 user signals, bank VCCIO, PLL and RAM utilization, fitter messages and setup/hold at every analyzed corner. In TimeQuest review ignored constraints, generated clocks, unconstrained paths, clock-domain crossings and SDRAM capture. The SDC contains initial timing budgets. Measure the real AGA input window. Native compilation and hardware validation remain open.

[Quartus Prime Lite 19.1 for Linux](https://www.altera.com/downloads/fpga-development-tools/quartus-prime-lite-edition-design-software-version-19-1-linux)
