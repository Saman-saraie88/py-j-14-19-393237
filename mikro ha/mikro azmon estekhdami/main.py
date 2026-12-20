





import azmon
from natije import namayesh_natije

while True:
    entekhab = input("1.shoroo azmoon \n2.namayesh natije \n3.shoroo mojadad \n4.khoroj \ngozine ra entekhab konid: ")

    match entekhab:
        case "1":
            azmon.bargozari_azmon("azmoon tamam shod. baraye didan natije gozine 2 ra bezanid")

        case "2":
            namayesh_natije(azmon.nomre)

        case "3":
            azmon.bargozari_azmon("azmoon mojadad tamam shod. baraye didan natije gozine 2 ra bezanid")

        case _:
            break