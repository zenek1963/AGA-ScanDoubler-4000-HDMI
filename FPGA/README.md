# Bufor pól PAL / PAL field buffers

## Quartus · E06

[Pełna karta z instrukcją kompilacji / Full board design and build instructions](Quartus/card_e06)

## Quartus · E05

**PL.** Gotowe projekty do analizy obu bloków RTL, komendy symulacji i status wsadu dla MAX 10. [Instrukcja PL / EN](Quartus/README.md)

**EN.** Open the two Quartus projects to analyze the RTL blocks. The guide covers simulation, the board pin map and the status of the programming image. [Guide PL / EN](Quartus/README.md)

`field_pages.sv` zarządza dwiema stronami pamięci. Przyjmuje najpierw pole parzyste, potem nieparzyste. Ukończoną parę udostępnia na granicy wyświetlanej klatki. Przy pierwszym uruchomieniu wyjście należy wygasić do ustawienia `display_valid`. Pominięte lub przerwane pole nie zastępuje poprawnego obrazu.

`pal_weave_layout.sv` rozmieszcza dwa piksele RGB888 w trzech kolejnych 16-bitowych słowach SDRAM. Pole parzyste zajmuje wiersze 0, 2, 4 itd. Pole nieparzyste zajmuje wiersze 1, 3, 5 itd. Przykładowe aktywne okno 720 × 576 potrzebuje 1 244 160 bajtów na klatkę. Dwie strony zajmują 2 488 320 bajtów. Sygnał `valid` kwalifikuje adres.

The page manager operates in one clock domain. The capture front end must identify field parity, assert `field_commit` only after a complete field is written, and abort a partial field on loss of sync. The display side asserts `frame_boundary` after reads from its previous page have retired. Capture can resume on the same edge as a handover. While a complete pair awaits handover, new input fields are dropped. Buffering and clock-domain crossing belong in the top-level integration. On reset or video-mode change, invalidate the display until a new full pair is ready.

The simulation uses the active 720 × 576 window, two pixels per group and two pages. It checks all 414,720 groups, row interleaving, word ordering, range limits and page ownership. Fitting to the MAX 10, SDRAM commands and refresh, actual video timing and HDMI output are subsequent steps.

## Test / Simulation

From this directory with Icarus Verilog 12 or later:

```sh
iverilog -g2012 -s tb_weave -o /tmp/retro_aga_weave.vvp field_pages.sv pal_weave_layout.sv tb_weave.sv
vvp /tmp/retro_aga_weave.vvp
```

Oczekiwany wynik / Expected result:

```text
PASS field page ownership, RGB888 packing and 414720 two-pixel groups
```

## E05 · Quartus

Plik [sdram_e05.qsf](sdram_e05.qsf) przypisuje 38 portów pamięci do U1. Włącz go do projektu kontrolera. Nazwy portów i piny U2 są w [tabeli CSV](../Elektronika/SDRAM_MAX10_E05.csv). Zegary i opóźnienia SDC trzeba określić dla rzeczywistego kontrolera, PLL i modelu I/O.

The QSF fragment covers the SDRAM interface for 10M08SAE144C8G. Source it from the controller project. Clock, I/O delay constraints and fitted timing reports require the implemented controller and its PLL configuration.
