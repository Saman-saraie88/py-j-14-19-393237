





import kharid
from namayesh_mahsol import namayesh_mahsulat
from sabad_kharid import namayesh_sabad
from mojodi import namayesh_mojudi

while True:
    entekhab = input("1.namayesh mahsulat \n2.kharid mahsul \n3.namayesh sabad kharid \n4.namayesh mojudi kif pul \n5.khoruj \nshomare mored nazar ra entekhab konid: ")

    match entekhab:
        case "1":
            namayesh_mahsulat()
        case "2":
            kharid.kharid()
        case "3":
            namayesh_sabad(kharid.nam_mahsol, kharid.tedad_mahsol)
        case "4":
            namayesh_mojudi(kharid.kif_pul)
        case _:
            break