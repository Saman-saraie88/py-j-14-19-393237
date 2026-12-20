





from adi import kharid_adi
from vip import kharid_vip
from faktor import namayesh_faktor

nam = ["adi", "VIP"]
gheymat = [100000, 200000]
tedad = [0, 0]
hazine = [0, 0]

while True:
    sinama = input("1.kharide blite adi \n2.kharide blite VIP \n3.namayeshe faktor \n4.khoroj \nkodam gozine ra entekhab mikonid? ")
    match sinama:
        case "1":
            kharid_adi(tedad, hazine, gheymat)

        case "2":
            kharid_vip(tedad, hazine, gheymat)

        case "3":
            namayesh_faktor(nam, tedad, hazine)
            break

        case _:
            break