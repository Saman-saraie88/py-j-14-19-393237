






from sabt import *
from zaman_daro import *
from zaman_poshak import *
from ghaza import *
from namayesh import *

salmandan = []
sabt_zaman_daro = []
sabt_zaman_poshak = []
sefareshat_ghaza = []
nam_daroha = ["moolti vitaamin", "vitaamin B12", "manyaziom", "fmi laakat tooplaas", "veyvativan", "lipoofoolyek", "bisglisinaat bivarooveytaal"]

while True:

    entekhab = input("1.sabt salmand va daro \n2.sabt zaman daro \n3.sabt zaman avaz kardan poshak \n4.sefaresh ghaza \n5.moshahede salmandan\n6.khoroj \nyeki az gozine ha ro entekhab konid: ")

    match entekhab:
        case "1":
            sabt_salmand(salmandan, sabt_zaman_daro, sabt_zaman_poshak, nam_daroha)
        case "2":
            zaman_daro(sabt_zaman_daro)
        case "3":
            zaman_poshak(sabt_zaman_poshak)
        case "4":
            sefaresh_ghaza(salmandan, sefareshat_ghaza)
        case "5":
            namayesh_salmandan(salmandan)
        case "6":
            print("khodahafez")
            break
        case _:
            print("gozine eshtebah ast")