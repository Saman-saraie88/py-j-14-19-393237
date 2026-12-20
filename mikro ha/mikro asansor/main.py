





import asansor
from bazgasht import bazgasht_sefr
from namayesh import namayesh_tabagheh
from gozaresh import gozaresh_payan

while True:

    entekhab = input("1.entekhab tabagheh \n2.namayesh tabagheh felli \n3.bazgasht be tabagheh sefr \n4.khorooj \ngozine ra vared konid: ")

    match entekhab:
        case "1":
            asansor.entekhab_tabagheh()
        case "2":
            namayesh_tabagheh(asansor.tabagheh_felli)
        case "3":
            bazgasht_sefr()
        case "4":
            gozaresh_payan(asansor.harekat)
            break
        case _:
            print("gozine eshtebah ast")