# Quartus · AGA ScanDoubler 4000 HDMI ALFA 1.0 E05

**PL.** E05 ma źródła i symulację dwóch bloków bufora obrazu. Wsady całej karty w formatach SOF i POF są jeszcze w opracowaniu. Poniższe projekty służą do analizy logiki na komputerze.

**EN.** E05 includes two frame-buffer RTL blocks and their simulation. The full card programming image (SOF/POF) is pending. These block projects are for analysis on a computer.

| Otwórz / Open | Działanie / Purpose |
|---|---|
| [field_pages.qpf](field_pages/field_pages.qpf) | Przełączanie stron bufora po ukończeniu pary pól, obsługa przerwanego pola / Frame-page handover after a completed pair and handling aborted fields. |
| [pal_weave_layout.qpf](pal_weave_layout/pal_weave_layout.qpf) | Adresy linii parzystych i nieparzystych, pakowanie RGB888 w słowa 16-bitowe / Interleaved field addresses and RGB888 packing into 16-bit words. |
| [sdram_e05.qsf](../sdram_e05.qsf) · [Tabela pinów / Pin map](../../Elektronika/SDRAM_MAX10_E05.csv) | 38 przypisań SDRAM U1–U2 dla przyszłego projektu całej płytki / 38 physical SDRAM assignments for the future board-level project. |

## Polski

1. Rozpakuj całe archiwum. Zachowaj katalogi `FPGA` i `Elektronika` obok siebie. W maszynie z Ubuntu użyj **Quartus Prime Lite 19.1** z pakietem **MAX 10 Device Support** dla tej samej wersji. Do analizy i symulacji płytka i USB-Blaster są zbędne.
2. W Quartusie wybierz **File → Open Project**, a następnie `FPGA/Quartus/field_pages/field_pages.qpf`. W **Assignments → Device** powinien być wybrany **10M08SAE144C8G**.
3. Uruchom **Processing → Start → Start Analysis & Elaboration**. Obejrzyj hierarchię modułu w **Project Navigator**. Powtórz dla `pal_weave_layout.qpf`. Przy analizie samych bloków nie ma etapu programowania. Tabela pinów SDRAM odnosi się do fizycznych portów przyszłego kontrolera.
4. Uruchom poniższą symulację z katalogu `FPGA`. Sprawdza oba bufory, przeplot, pakowanie danych i reakcję na przerwane pole. Wynik PASS dotyczy logiki RTL.

## English

1. Extract the entire archive and keep the `FPGA` and `Elektronika` directories side by side. Install **Quartus Prime Lite 19.1** and the matching **MAX 10 Device Support** package. Both analysis and simulation run on the computer.
2. Choose **File → Open Project** and open `FPGA/Quartus/field_pages/field_pages.qpf`. Verify **10M08SAE144C8G** under **Assignments → Device**.
3. Run **Processing → Start → Start Analysis & Elaboration** and inspect the module hierarchy in **Project Navigator**. Repeat for `pal_weave_layout.qpf`. The two projects describe logic blocks. The SDRAM pin map belongs to the physical ports of the future board controller.
4. Run the simulation below from the `FPGA` directory. It exercises both frame pages, field interleaving, RGB packing and aborted fields. A PASS covers RTL behavior.

### Terminal · Ubuntu

Analiza w Quartusie, z katalogu `FPGA`. Polecenie `quartus_map` musi być w PATH. / Quartus analysis from the `FPGA` directory, with `quartus_map` on PATH.

```sh
(cd Quartus/field_pages && quartus_map field_pages --analysis_and_elaboration)
(cd Quartus/pal_weave_layout && quartus_map pal_weave_layout --analysis_and_elaboration)
```

Symulacja funkcjonalna, z tego samego katalogu, przy użyciu Icarus Verilog 12. / Functional simulation from the same directory using Icarus Verilog 12.

```sh
iverilog -g2012 -s tb_weave -o /tmp/scandoubler_e05.vvp field_pages.sv pal_weave_layout.sv tb_weave.sv && vvp /tmp/scandoubler_e05.vvp
```

Oczekiwany komunikat / Expected result

```text
PASS field page ownership, RGB888 packing and 414720 two-pixel groups
```

**Weryfikacja pakietu / Package verification.** Symulację uruchomiono w Icarus Verilog 12. Sprawdzono nazwy modułów, ścieżki źródeł i zgodność 38 przypisań z tabelą E05. Analiza w Quartusie i test na sprzęcie pozostają do wykonania. / The simulation ran in Icarus Verilog 12. The module names, source paths and all 38 assignments were checked against the E05 pin table. Native Quartus analysis and hardware testing are pending.

## Wsady całej karty / Board programming files

**PL.** Do działającego wsadu potrzebne są jeszcze moduł nadrzędny karty, wejście AGA z rozpoznaniem pól, kontroler SDRAM z inicjalizacją i odświeżaniem oraz generator obrazu dla TFP410. Integracja wymaga zegarów i PLL, przejść między domenami zegara, pełnego pinoutu i ograniczeń czasowych SDC. E05 ma zarezerwowane piny programowania JTAG. Próbę na sprzęcie będzie można wykonać po wyprowadzeniu JTAG i podłączeniu toru wideo. Docelowy pakiet ma obejmować projekt integracyjny QPF/QSF z RTL i SDC, instrukcję kompilacji, wynik dopasowania i analizy czasowej oraz rozróżnienie między testem na sprzęcie a symulacją.

**EN.** A working image needs a board top level, AGA capture and field detection, an SDRAM controller with initialization and refresh, and output timing for the TFP410. Integration also needs clocks and PLLs, clock-domain crossings, a complete pinout and SDC timing constraints. E05 reserves the JTAG pins. Hardware programming and video tests need the JTAG and video interfaces wired. The planned integration package includes QPF/QSF, RTL and SDC sources, build instructions, fitter and timing results, and a record of bench tests distinct from simulation.

| Plik / File | Przeznaczenie / Use |
|---|---|
| `.sof` | Ulotna konfiguracja MAX 10 przez JTAG, do pierwszego uruchomienia / Volatile configuration via JTAG for bring-up. |
| `.pof` | Trwała konfiguracja wewnętrznej pamięci CFM. Sposób generowania zależy od wybranego trybu konfiguracji / Persistent configuration in internal CFM. Generation depends on the selected configuration mode. |

[Altera · Quartus Prime Lite 19.1 for Linux](https://www.altera.com/downloads/fpga-development-tools/quartus-prime-lite-edition-design-software-version-19-1-linux) · [Altera · MAX 10 POF and configuration options](https://docs.altera.com/r/docs/683865/current/max-10-fpga-configuration-user-guide/pof-and-icb-settings)
