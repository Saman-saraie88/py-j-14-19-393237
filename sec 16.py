

masraf_kol = 0
tedad_mah = 0

while True:

    entekhab = (input(
        "1.sabt masraf bargh \n2.mohasebe hazine \n3.namayesh vaziate masraf \n4.khoroj \nentekhab konid: "))

    match entekhab:

        case "1":
            tedad_mah = int(input("Tedad mah masrafy ra vared konid: "))
            for i in range(1, tedad_mah + 1):
                masraf = int(input(f"masraf mah {i} (kWh): "))
                masraf_kol = masraf_kol + masraf

            print("Masraf ba movafaghiat sabt shod!\n")
            continue

        case "2":
            if masraf_kol <= 100:
                gheymat = 500

            elif 100 < masraf_kol <= 300:
                gheymat = 1000

            elif masraf_kol > 300:
                gheymat = 1500

            hazine = masraf_kol * gheymat

            print("majmooe masraf: ", masraf_kol, "kWh")
            print("gheymat har vahed: ", gheymat, "T")
            print("hazine kol: ", hazine, "T\n")
            continue

        case "3":
            print("majmooe masraf:", masraf_kol, "kWh")

            if masraf_kol <= 100:
                print("vaziate masraf: kam\n")

            elif 100 < masraf_kol <= 300:
                print("vaziate masraf: moteadel\n")

            elif masraf_kol > 300:
                print("vaziate masraf: ziad\n")
                continue

        case _:
            print("Entekhab namotabar ast!\n")
