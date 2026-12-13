# RetroZen AGA ScanDoubler 4000 HDMI · ALFA 1.0

**Przymiarka w A4000D, 13.12.2026.** Właściciel potwierdził na swoim egzemplarzu osadzenie obu języków slotu Video, położenie śruby śledzia i dostęp wtyku HDMI. Wymiar od prawej krawędzi J1 do głównej krawędzi PCB przy śledziu wynosi 32 mm.

**A4000D fit check, 2026-12-13.** The owner confirmed that both video-slot tongues seat correctly, the bracket screw aligns and the HDMI plug is accessible on his machine. The distance from the right edge of J1 to the main bracket-side PCB edge is 32 mm.

**M02 · przymiarka mechaniczna / mechanical fit sample**  
Amiga 4000 Desktop Rev.B | Video 36 + 54 | HDMI Type A | MAX 10

## Zmiana według pomiaru A4000D

W widoku od strony elementów odcinek od prawej pionowej ścianki języka J1 (krótsza sekcja Video 36) do głównej prostej krawędzi PCB przy śledziu wynosi **32,00 mm**. Punkty pomiarowe zaznaczono na stronie 1 PDF oraz rzeczywistym wymiarem na warstwie Dwgs.User w KiCadzie. Końce odcinka leżą na barku języka, na wysokości h = 8,60 mm. Dokumentacja przyjmuje informację właściciela o odległości między krawędziami laminatu.

W M01 było 31,22 mm. Główna krawędź przesunęła się o 0,78 mm ku śledziowi. Osie kontaktów J1 i J2, H1/H2, gniazdo i okno HDMI mają te same współrzędne co w M01. Lokalny występ pod HDMI sięga dodatkowo 0,62 mm ku śledziowi. Przy tej interpretacji od prawej ścianki J1 do występu jest 32,62 mm, a do nominalnego lica blachy 33,72 mm. Dopasowanie ucha i gniazda do egzemplarza A4000D wymaga przymiarki.

## PL · Jak wykonać przymiarkę

1. Wydrukuj strony 1 i 2 pliku `Dokumentacja/RetroZen_A4000D_HDMI_M02_1do1.pdf` na A4 poziomo przy 100%. Sprawdź linijką odcinki 100 i 50 mm. Wytnij po środku linii obrysu. Do sprawdzenia grubości użyj gładkiego, nieprzewodzącego wzornika 1,60 mm.
2. Przy odłączonym zasilaniu porównaj oba języki ze slotem. J1 leży bliżej śledzia. J2 ma 27 pozycji na każdym licu, z ciągłym laminatem. Sprawdź, czy przegroda w Twoim gnieździe dopuszcza taki język. Jeżeli wzornik stawia opór, wyjmij go i zaznacz miejsce kolizji.
3. Porównaj śledź z oryginalną zaślepką A4000D. Najpierw osadź dolny język, potem sprawdź ucho śruby obudowy, przyleganie panelu oraz dwa mocowania PCB. Użyj M3 z nakrętkami. Otwory łapek mają Ø3,40 mm i są przelotowe. Wzornik STL odwzorowuje nominalną blachę 0,8 mm i służy wyłącznie do przymiarki.
4. Sprawdź położenie otworu z rzeczywistym gniazdem Amphenol 10029449-001RLF i własnym kablem HDMI. Oceń pełne wsunięcie wtyku i odstęp jego obudowy od sąsiedniego śledzia. Strona 3 PDF służy do zapisania wyniku i korekt.

## Geometria

| Wymiar | Wartość nominalna |
|---|---:|
| PCB z lokalnym występem pod HDMI | 161,12 × 110,00 × 1,60 mm |
| Prawa ścianka J1 do głównej krawędzi PCB | **32,00 mm** |
| Główna krawędź PCB do wewnętrznego lica blachy | 0,92 mm |
| Rozstaw osi pierwszych par styków J1 i J2 | 53,34 mm |
| Osie par 1/2 w J1 i J2 od tylnej bazy | 36,22 i 89,56 mm |
| J2, osie par 43/44 oraz 53/54 od tylnej bazy | 142,90 i 155,60 mm |
| H1, H2 od tylnej bazy | 8,70 mm od lica; 6,98 mm od głównej krawędzi PCB |
| Osie H1, H2 od końców języków | 16,07 i 103,17 mm |
| Otwory w PCB / rozstaw | Ø3,50 / 87,10 mm |
| Śledź, długość do płaszczyzny ucha / szerokość części głównej | 120,00 / 18,40 mm |
| Środek otworu od końców języków / nad F.Cu | 56,00 / 3,05 mm |
| Okno HDMI, wzdłuż / w poprzek śledzia | 16,60 × 7,60 mm, R0,55 |
| Nominalny odstęp lokalnego występu PCB od wewnętrznego lica blachy | 0,30 mm |
| Czoło ekranu HDMI za licem zewnętrznym | 0,10 mm |

W rysunku Commodore na s. 104 dwie skrajne grupy rozszerzenia mają punkty odniesienia 142,90 mm i 155,60 mm (142,90 + 12,70). Pozycje czynnej końcowej grupy pokrywają się z rastrem ciągłego J2. Kształt języka M02 pochodzi z RetroZen AGA VideoLink ALFA 0.2. Rysunek Commodore pokazuje podcięcie w tej części. Kontrola gniazda w rzeczywistym egzemplarzu rozstrzyga dopasowanie laminatu.

Położenie języków względem śledzia, otwory i długość śledzia oparto na rysunku Commodore G44. Prostą krawędź PCB ustala wymiar użytkownika 32,00 mm. Szerokość części głównej 18,40 mm przyjęto z katalogu Keystone jako wymiar porównawczy pełnowymiarowej zaślepki. Profil dolnego języka, grubość, wysięg i wycięcie ucha śruby, poprzeczne położenie panelu względem F.Cu, dwie łapki M3 oraz okno HDMI to wymiary projektu M02 do pomiaru na A4000D. Model ma ostre zgięcia nominalne. Promienie gięcia, rozwinięcie blachy, tolerancje i sposób wykonania łapek wymagają opracowania po próbie. Wymiary złączy i otworów odnoszą się do osi geometrii.

## Pamięć pola i elektronika

Na U1 zarezerwowano pole pod Altera MAX 10 10M08SAE144C8G. Obok leży U2 z footprintem TSOP-II-54 dla ISSI IS42S16400N-7TL, 4 M × 16 bitów (8 MiB). U3 przy HDMI to footprint TI TFP410PAP w obudowie PowerPAD. Wyjścia TMDS są skierowane do J3. Nadajnik wysyła obraz TMDS zgodny z DVI przez gniazdo HDMI. Wersja M02 przewiduje obraz, audio pozostaje w Amidze.

Dla Workbencha FPGA ma zidentyfikować parzystość pola, zapisać linie obu pól w odpowiednich rzędach i wyświetlać progresywnie kompletną parę (weave). Dwa banki obrazu umożliwią odczyt kompletnej pary w czasie zapisu następnej. Przykład aktywnego obrazu 720 × 576 w RGB888 wymaga 622 080 B na pole, 1 244 160 B na parę i 2 488 320 B na dwie pary. Dla nieruchomego tekstu oznacza to obecność obu zestawów linii przy każdym odświeżeniu monitora. Przy ruchu pola pochodzą z różnych chwil i mogą dawać grzebień.

Przy 50 polach/s i odczycie 50 pełnych obrazów/s powyższy przykład daje 31,104 MB/s zapisu i 62,208 MB/s odczytu aktywnych pikseli przy ciasnym pakowaniu RGB888. Do dalszej weryfikacji należą narzuty kontrolera SDRAM, format zapisu, odświeżanie pamięci, budżet pinów MAX 10, wejścia 5 V slotu i synchronizacja wyjścia w PAL/NTSC. KiCad zawiera geometrię mechaniczną na bazie czterowarstwowej, footprinty J1–J3, U2, U3 i otwory. U1 jest obrysem rezerwacji miejsca. Pierwszy arkusz schematu w katalogu Elektronika opisuje cztery pary TMDS U3–J3. Ich nazwy, numery padów i polaryzację porównano między netlistą KiCada a zapisem PCB. Każda sieć ma dwa końce do trasowania. Arkusz obejmuje jedynie wyjścia różnicowe nadajnika. Do kolejnych etapów należą integracja całego schematu (w tym zasilania i odsprzęgania nadajnika, ESD, DDC i HPD), trasowanie, wsad i próba obrazu.

## EN · Physical fit and field memory

The right flank of the shorter J1 laminate tongue is 32.00 mm from the main straight PCB edge on the bracket side. The local HDMI nose extends another 0.62 mm. In M01 the main-edge dimension was 31.22 mm.

Print the first two PDF pages on landscape A4 at actual size. Verify both the 100 mm and 50 mm reference bars. With the Amiga disconnected, compare the 36-contact rear tongue and the continuous 54-contact tongue with the daughterboard sockets, including the key area around J2 contacts 37–42. Check a smooth 1.60 mm dummy for full seating without force. Compare the bracket tongue, case-screw ear, transverse offset and both PCB mounting holes against the original A4000D case. Fit a real HDMI Type A receptacle and plug to check insertion and adjacent-slot clearance. Record offsets, with direction, on PDF page 3.

M02 reserves a MAX 10 device, 8 MiB of SDRAM on a 16-bit bus and a TFP410 DVI-compatible video transmitter. The intended Workbench interlace mode pairs fields for progressive display of fine static text. Two complete RGB888 frames at 720 × 576 occupy 2,488,320 bytes. The four TMDS differential pairs are assigned to U3 and J3 in the working schematic and PCB. Copper routing, pin planning, memory scheduling, video timing and hardware validation are pending. The nominal assembly was checked for solid overlaps. Final sheet-metal tooling requires measured chassis offsets, bend allowances and a real plug-fit test.

## Pliki / Files

- `KiCad/` — edytowalna płytka i lokalna biblioteka styków krawędziowych. Otwórz plik PCB w KiCadzie 10.
- `Elektronika/` — pierwszy samodzielny arkusz KiCada i podgląd PDF. Osiem sieci TMDS stanowi część przyszłego schematu karty.
- `Mechanika/` — złożenie STEP, osobne bryły STL płytki i śledzia, obrys PCB w DXF, bazy w JSON oraz źródło parametryczne złożenia.
- `Dokumentacja/` — PDF 1:1, widok złożenia i wyniki kontroli cyfrowych.

## Dokumentacja odniesienia / References

- Commodore, A4000/A3000 Hardware Developer Notes rev. 1.11, rozdz. 16, s. 103–104 (strony PDF 115–116). https://amiga.net.au/files/Tech_Amiga/Commodore_A4000-A3000_Hardware_Developer_Notes_v1.11_ocr.pdf#page=116
- Commodore, Amiga 4000 User’s Guide, Appendix B, Video Slot. https://www.retromaniek.pl/wp-content/uploads/2019/04/Commodore-Amiga-4000-User-Guide.pdf#page=95
- Keystone Electronics, katalog K75, s. 132, pełnowymiarowe zaślepki. https://www.keystone-europe.com/wp-content/uploads/2025/08/multi-purpose-hardware.pdf#page=6
- Amphenol, 10029449-001RLF, rysunek wymiarowy 10029449 rev. Y. https://www.amphenol-cs.com/product/10029449001rlf.html
- ISSI, IS42S16400N / IS45S16400N. https://www.issi.com/WW/pdf/42-45S16400N.pdf
- Altera, 10M08SAE144C8G. https://www.altera.com/products/fpga/max/10/10m08-e144/10M08SAE144C8G
- Texas Instruments, TFP410PAP. https://www.ti.com/lit/ds/symlink/tfp410.pdf
