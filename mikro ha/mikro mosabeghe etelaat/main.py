





from mosabeghe import shoroe_mosabeghe
from emtiaz import moshahede_emtiaz
from rotbe import namayesh_rotbe

emtiazha = [0, 0]

while True:
    entekhab = input("1.shorooe mosabeghe \n2.moshahede emtiaz \n3.namayesh rotbe \n4.khorooj \nentekhab konid: ")
    match entekhab:
        case "1":
            shoroe_mosabeghe(emtiazha)
        case "2":
            moshahede_emtiaz(emtiazha)
        case "3":
            namayesh_rotbe(emtiazha)
        case _:
            break