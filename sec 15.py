

blite_adi = 0
blite_VIP = 0
hazine_adi = 0
hazine_VIP = 0

while True:
    sinama = input(
        "1.kharide blite adi \n2.kharide blite VIP \n3.namayeshe faktor \n4.khoroj \nkodam gozine ra entekhab mikonid? ")
    match sinama:
        case "1":
            blite_adi = int(input("tedade blit ra bego: "))
            hazine_adi = blite_adi * 100000
            if blite_adi > 5:
                print("shoma shamele 15% takhfif shodid")
                hazine_adi = hazine_adi * 0.85
            print("mablaghe pardakhti: ", hazine_adi, "T"), print()
            continue

        case "2":
            blite_VIP = int(input("tedade blit ra bego: "))
            hazine_VIP = blite_VIP * 200000
            if blite_VIP > 5:
                print("shoma shamele 15% takhfif shodid")
                hazine_VIP = hazine_VIP * 0.85
            print("mablaghe pardakhti: ", hazine_VIP, "T"), print()
            continue

        case "3":
            print("faktore shoma: \n")
            print("tedad blite adi: ", blite_adi)
            print("tedad blite VIP: ", blite_VIP)
            print("hazine blite adi: ", hazine_adi, "T")
            print("hazine blite VIP: ", hazine_VIP, "T")
            print("jam kol: ", hazine_adi + hazine_VIP, "T")

            break

        case _:
            print("entekhab eshtebah ast")
            break
