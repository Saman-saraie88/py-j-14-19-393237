





from sabt import sabt_masraf
from hazine import mohasebe_hazine
from vaziat import namayesh_vaziat

masraf_list = []

while True:

    entekhab = input("1.sabt masraf bargh \n2.mohasebe hazine \n3.namayesh vaziate masraf \n4.khoroj \nentekhab konid: ")

    match entekhab:

        case "1":
            sabt_masraf(masraf_list)

        case "2":
            mohasebe_hazine(masraf_list)

        case "3":
            namayesh_vaziat(masraf_list)

        case _:
            break