





from namayesh_mojodi import namayesh_mojodi
from variz import variz_vajh
from bardasht import bardasht_vajh
from enteghal import enteghal_vajh

mojodi_avalie = [5000000]

while True:
    ATM = input("1.moshahede mojodi \n2.variz \n3.bardasht vajh \n4.enteghale vajh \n5.khoroj \nkodam gozine: ")
    match ATM:
        case "1":
            namayesh_mojodi(mojodi_avalie)
        case "2":
            variz_vajh(mojodi_avalie)
        case "3":
            bardasht_vajh(mojodi_avalie)
        case "4":
            enteghal_vajh(mojodi_avalie)
        case _:
            break