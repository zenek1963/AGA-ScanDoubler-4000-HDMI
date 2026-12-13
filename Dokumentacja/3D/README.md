# PCB 3D · ALFA 1.0

## E06

[Widok góry / Top](RetroZen_A4000D_HDMI_E06_top.png) · [Widok dołu / Bottom](RetroZen_A4000D_HDMI_E06_bottom.png)

PL. Widoki pochodzą z wytrasowanej E06. Y1 pokazano nominalną obwiednią korpusu Abracon ASE 3,2 × 2,5 × 1,2 mm. Dopasowanie M02 w obudowie A4000D potwierdził właściciel.

EN. Both native renders use the routed E06 board. Y1 uses the nominal 3.2 × 2.5 × 1.2 mm Abracon ASE body envelope. The owner confirmed the M02 fit in the A4000D.

**PL.** Na widoku góry śledź jest po prawej, na widoku spodu po lewej. Oba ujęcia pokazują styki Video u dołu. Aby zobaczyć złożenie w KiCadzie, otwórz plik PCB i naciśnij `Alt+3`. Model śledzia ma początek w osi H1 i jest przypisany do tego otworu. Otwór H2 pokrywa się z drugą łapką.

**EN.** The bracket is on the right in the top view and on the left in the bottom view. Both show the video-slot fingers along the lower edge. Open the PCB in KiCad and press `Alt+3` to inspect the assembly. The bracket model is attached to H1, with its second tab aligned to H2.

**Przymiarka CAD / CAD fit.** Odstęp minimalny między bryłami śledzia M02 i gniazda J3 wynosi **0,75 mm** przy nominalnym położeniu. Pomiar obejmuje model KiCad Amphenol 10029449-x01xLF. Tolerancje gięcia blachy, montażu i wtyczka kabla wymagają próby w obudowie. / The M02 bracket and the KiCad Amphenol 10029449-x01xLF connector model have **0.75 mm** minimum clearance at nominal placement. Chassis fit, sheet-metal and assembly tolerances, and cable-plug fit still require a physical check.

## Regeneracja / Regeneration

KiCad 10, Python 3, Pillow, standardowa biblioteka modeli 3D KiCada / standard KiCad 3D models. Uruchom w katalogu głównym projektu / Run from the repository root.

```sh
python3 Mechanika/Zrodla/render_3d.py KiCad/RetroZen_A4000D_HDMI_E05.kicad_pcb
```

**PL.** Przy kolejnym wydaniu podaj plik PCB właściwej rewizji. Skrypt zapisuje oba widoki w tym katalogu z nazwą płytki. Jeśli modele są poza domyślną ścieżką, podaj katalog zawierający foldery `.3dshapes` przez `--models`. W opisie wydania podlinkuj oba PNG.

**EN.** Supply the actual release PCB when rendering a later revision. Both files are written here with that board's name. For a non-default model installation, pass the directory containing the `.3dshapes` folders using `--models`. Link both images in the release notes.

Model U1 ma 144 wyprowadzenia i pole masy 5 × 5 mm według rysunku Altery 04R-00476. / U1 is a nominal package model using the Altera 04R-00476 outline, with 144 leads and a 5 × 5 mm exposed pad. [Źródło CAD / CAD source](../../Mechanika/Zrodla/max10_e144.py)
