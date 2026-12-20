




import azmon
from natije import namayesh_natije

while True:
    entekhab = input("1.shoroe azmon \n2.namayesh natije \n3.khoroj \nentekhab konid: ")
    match entekhab:
        case "1":
            azmon.shoroe_azmon()
        case "2":
            namayesh_natije(azmon.emtiaz)
        case "3":
            break