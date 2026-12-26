##############################################################################
#
#  PROJEKT:   Zauberwuerfel 1.1 fuer FreeGEOS
#  DATEI:     zwuerf.gp  -  Geode-Parameter fuer den GLUE-Linker
#
##############################################################################

name     zwuerf.app
longname "Zauberw\237rfel"

# Kennung ZWRF mit eigener Hersteller-ID 16506 (Programm und Icon)
tokenchars "ZWRF"
tokenid    16506

type   appl, process, single
class  ZProcessClass
appobj ZApp

heapspace 6000
stack     4000

library geos
library ui
library ansic
library sound

resource AppResource  ui-object
resource Interface    ui-object
# Der Wuerfel laeuft im UI-Thread; der Prozess-Thread spielt die Klaenge.
resource Content      ui-object
resource ICONRESOURCE ui-object
resource StringsUI    lmem read-only shared
resource CoreCode     code read-only shared
resource DrawCode     code read-only shared
resource GameCode     code read-only shared
resource DatCode      code read-only shared

export ZContentClass
export ZPanelClass
