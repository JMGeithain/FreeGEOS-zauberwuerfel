# Zauberwürfel für FreeGEOS

Der Drehwürfel in elf Größen, von 2x2x2 bis 12x12x12, räumlich gezeichnet und
animiert. FreeGEOS-Fassung von
[Zauberwürfel für GeoWorks 1](https://github.com/JMGeithain/GeoWorks-1-zauberwuerfel).

![Zauberwürfel in FreeGEOS](bilder/zauberwuerfel.gif)

| 12x12x12 im ganzen Fenster | VGA mit 16 Farben |
|---|---|
| ![12x12x12](bilder/zwoelfer.png) | ![VGA](bilder/vga-16-farben.png) |

## Installation

`fertig/ZWUERF.GEO` in den Ordner `WORLD` kopieren und **Zauberwürfel** öffnen.
`ZWUERFEC.GEO` ist die Fehlerprüf-Version für ein EC-System.

## Bedienung

| Eingabe | Wirkung |
|---|---|
| an einem Stein ziehen | seine Ebene drehen, auch innere |
| daneben oder mit der rechten Taste ziehen | Ansicht drehen |
| Klick auf das kleine Bild *Von hinten* | von dort ansehen |
| **U D L R F B** | oben, unten, links, rechts, vorn, hinten im Uhrzeigersinn |
| mit Umschalt | gegen den Uhrzeigersinn |
| **M E S** | die Mitte; bei gerader Zahl die beiden mittleren Ebenen |
| **1** bis **9**, Bild auf/ab | Ebene für diese Tasten, von außen gezählt; 10 bis 12 als zwei Ziffern |
| **W** | mehrere Ebenen zugleich: alle bis zur gewählten |
| **+ −** | größerer oder kleinerer Würfel |
| Pfeiltasten, **V** | Ansicht drehen, normale Ansicht |
| **F2** | mischen |
| Strg+Z oder Rückschritt, Strg+Y | Zug zurück, Zug vor |
| Esc | Rücklauf anhalten |

„Vorn“ ist immer die Seite, die gerade am meisten zu dir zeigt.

- **Alles zurück** rechnet keine Lösung aus, sondern dreht alle Züge und das
  Mischen zurück. Danach zählt das Spiel nicht mehr für die Bestzeiten.
- Jede Größe behält ihren Stand, auch nach dem Beenden (Dateien
  `Zauberwuerfel 2` bis `12` in `PRIVDATA`).
- Der Verlauf fasst 3000 Züge. Danach vergisst er die ältesten, und
  *Alles zurück* ist nicht mehr möglich.
- Bestzeiten stehen in `USERDATA\ZWUERF.DAT`, die Optionen in `GEOS.INI` unter `[Zauberwuerfel]`.
- *Optionen → Tempo der Drehung → Sofort* schaltet die Animation ab.

## Quelltext

| Datei | Inhalt |
|---|---|
| `zwuerf.goc` | Klassen, Menüs, Dialoge, Zustand, Nachrichten – **hier anfangen** |
| `zkern.goh` | der Würfel: Aufkleber, Züge, Verlauf, mischen |
| `zgeo.goh` | Blickrichtung, Perspektive, Stein unter der Maus |
| `zbild.goh` | Zeichnen mit eigenem Flächenfüller, ohne Flackern |
| `zspiel.goh` | Ablauf, Maus, Tastatur, Spielstände, Bestzeiten |
| `zklang.goh` | Klänge |
| `zicon.goh` | Programmsymbol, erzeugt von `tools/make_icon.py` |
| `datei.goh` | Datenblöcke in `USERDATA\ZWUERF.DAT`; in mehreren Programmen gleich |

Alle Texte liegen in Ressourcen und lassen sich im ResEdit übersetzen. Noch
größere Würfel: `MAX_N` in `zwuerf.goc` erhöhen. Bis 15 reicht das Format der
Züge, `LIST_BYTES` in `zbild.goh` und das Größenmenü müssen mitwachsen.

## Bauen

```
copy Zauberwuerfel %LOCAL_ROOT%\Appl\Zauberwuerfel
cd %LOCAL_ROOT%\Appl\Zauberwuerfel
mkmf
pmake depend
pmake zwuerfec.geo
pmake zwuerf.geo
```

Kennung `ZWRF`, Hersteller-ID 16506.

## Geprüft

- `tools/pruefe_kern.c` vergleicht je Größe 4000 Zufallszüge mit einem zweiten,
  anders gerechneten Würfel und prüft das Treffen der Steine mit der Maus.
- In FreeGEOS (CI-latest, Dezember 2026) unter DOSBox 0.74: 800 x 600 mit 64K
  und 256 Farben, VGA 640 x 480 mit 16 Farben.
- Noch nicht geprüft: die Klänge (Testrechner ohne Ton) und die
  Fehlerprüf-Version, die einen EC-Kernel braucht.

## Änderungen

- 1.1: Bestzeiten stehen nicht mehr in der `GEOS.INI`, sondern in `USERDATA\ZWUERF.DAT`. Die
  `GEOS.INI` darf höchstens 25 000 Bytes groß werden, sonst startet FreeGEOS nicht.
  Alte Einträge ziehen beim ersten Start von selbst um.

2026 © Johannes Möller, Syhra – Apache-Lizenz 2.0
