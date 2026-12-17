





nam = ["adi", "VIP"]
gheymat = [100000, 200000]
tedad = [0, 0]
hazine = [0, 0]

while True:
    sinama = input("1.kharide blite adi \n2.kharide blite VIP \n3.namayeshe faktor \n4.khoroj \nkodam gozine ra entekhab mikonid? ")
    match sinama:
        case "1":
            tedad[0] = int(input("tedade blit ra bego: "))
            hazine[0] = tedad[0] * gheymat[0]
            if tedad[0] > 5:
                print("shoma shamele 15% takhfif shodid")
                hazine[0] = hazine[0] * 0.85
            print("mablaghe pardakhti: ", hazine[0], "T")
            print()

        case "2":
            tedad[1] = int(input("tedade blit ra bego: "))
            hazine[1] = tedad[1] * gheymat[1]
            if tedad[1] > 5:
                print("shoma shamele 15% takhfif shodid")
                hazine[1] = hazine[1] * 0.85
            print("mablaghe pardakhti: ", hazine[1], "T")
            print()

        case "3":
            print("faktore shoma: \n")
            jam_belit = hazine[0] + hazine[1]
            for i in range(2):
                print(f"tedad blite {nam[i]}: {tedad[i]}")
                print(f"hazine blite {nam[i]}: {hazine[i]} T")
            print(f"jam kol: {jam_belit} T")
            break

        case _:
            break