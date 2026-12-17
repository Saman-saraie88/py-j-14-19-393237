

mojoodi = 500000
majmoo = 0

tedad_roghan = 0
tedad_berenj = 0
tedad_makaroni = 0
tedad_ton_mahi = 0
tedad_gosht = 0

while True:

    entekhab = input(
        "1.namayesh mahsoolat \n2.kharid \n3.sabad kharid \n4.mojoodi kif pool \n5.khorooj \nentekhab kon: ")

    match entekhab:
        case "1":
            for i in range(1, 6):
                match i:
                    case 1:
                        print("roghan: 100000 toman")
                    case 2:
                        print("berenj: 200000 toman")
                    case 3:
                        print("makaroni: 30000 toman")
                    case 4:
                        print("ton mahi: 70000 toman")
                    case 5:
                        print("gosht: 200000 toman")
            print()
        case "2":
            esm = input(
                "esm mahsool (roghan/berenj/makarini/ton mahi/gosht): ")
            tedad = int(input("tedad: "))

            match esm:
                case "roghan":
                    gheymat = 100000
                case "berenj":
                    gheymat = 200000
                case "makaroni":
                    gheymat = 30000
                case "ton mahi":
                    gheymat = 70000
                case "gosht":
                    gheymat = 200000
                case _:
                    gheymat = 0

            gheymat_kol = gheymat * tedad

            if gheymat == 0:
                print("in mahsool vojood nadarad")
            elif tedad <= 0:
                print("tedad bayad bishtar az 0 bashad")
            elif gheymat_kol > mojoodi:
                print("mojoodi kafi nist")
            else:
                mojoodi -= gheymat_kol
                majmoo += gheymat_kol

                match esm:
                    case "roghan":
                        tedad_roghan += tedad
                    case "berenj":
                        tedad_berenj += tedad
                    case "makaroni":
                        tedad_makaroni += tedad
                    case "ton mahi":
                        tedad_ton_mahi += tedad
                    case "gosht":
                        tedad_gosht += tedad

                print("kharid anjam shod")

        case "3":
            if majmoo == 0:
                print("sabad kharid khali ast")
            else:
                for i in range(1, 6):
                    match i:
                        case 1:
                            if tedad_roghan > 0:
                                print("roghan:", tedad_roghan)
                        case 2:
                            if tedad_berenj > 0:
                                print("berenj:", tedad_berenj)
                        case 3:
                            if tedad_makaroni > 0:
                                print("makaroni:", tedad_makaroni)
                        case 4:
                            if tedad_ton_mahi > 0:
                                print("ton mahi:", tedad_ton_mahi)
                        case 5:
                            if tedad_gosht > 0:
                                print("gosht:", tedad_gosht)

        case "4":
            print("mojoodi:", mojoodi, "toman")

        case _:
            break
