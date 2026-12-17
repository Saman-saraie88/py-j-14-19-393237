








masraf_list = []

while True:

    entekhab = input("1.sabt masraf bargh \n2.mohasebe hazine \n3.namayesh vaziate masraf \n4.khoroj \nentekhab konid: ")

    match entekhab:

        case "1":
            tedad_mah = int(input("Tedad mah masrafi ra vared konid: "))

            for i in range(1, tedad_mah + 1):
                masraf = int(input(f"masraf mah {i} (kWh): "))
                masraf_list.append(masraf)

            print("Masraf ba movafaghiat sabt shod!\n")

        case "2":
            jam = 0
            for masraf in masraf_list:
                jam = jam + masraf

            if jam <= 100:
                gheymat = 500
            elif jam <= 300:
                gheymat = 1000
            else:
                gheymat = 1500

            hazine = jam * gheymat

            print("majmooe masraf:", jam, "kWh")
            print("gheymat har vahed:", gheymat, "T")
            print("hazine kol:", hazine, "T\n")

        case "3":
            jam = 0
            for masraf in masraf_list:
                jam = jam + masraf

            print("majmooe masraf:", jam, "kWh")

            if jam <= 100:
                print("vaziate masraf: kam\n")
            elif jam <= 300:
                print("vaziate masraf: motevaset\n")
            else:
                print("vaziate masraf: ziad\n")

        case "4":
            print("khoroj az barname")
            break

        case _:
            break