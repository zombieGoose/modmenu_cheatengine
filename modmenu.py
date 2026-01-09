from ReadWriteMemory import ReadWriteMemory

#cheatengine process und game öffnen
#health value im spiel verändenr
#danach im Spiel suchen

#doppelklick
#rechtslick
#generate poinetrmap
#pointerscan mit pointermap

#Spiel schließen und nochmal pointermap2
#browse this menu
#tools
#dann pointermap1 mit pointermap 2 vergleichen über tools

#offset ist immer gleich
# points vom base game address zu z.B Geld address
#ändert sich immer wenn das spiel neu geöffnet wird

rwm = ReadWriteMemory()

process = rwm.get_process_by_name("Tutorial-i386.exe")

process.open()

#gefunden durch 
#rechtsklick auf health value
#browse tools
#dissect pe header
#0x erklärt python das es hex value ist
#preferred image base 
#0x400000

#"Tutorial-i386.exe"+0017F150
baseadress  = 0x40000+0x17F150

#oder address für healthvalue für baseaddress eingeben ohne offsets
#ohne pointer keine offsets

#offset array keine Ahnung woher
healthpointer = process.get_pointer(baseadress, offsets=[0x108, 0xC4, 0x84, 0x144, 0x8, 0xC, 0x4B0])

while 1:
    value = process.read(healthpointer)
    print(value)