

mojodi_avalie = 5000000


while True:
    ATM = input(
        "1.moshahede mojodi \n2.variz \n3.bardasht vajh \n4.enteghale vajh \n5.khoroj \nkodam gozine? ")
    match ATM:
        case "1":
            print("mojodi: ", mojodi_avalie), print()
            continue

        case "2":
            variz = int(
                input("mablaghe varizi ra be hezar toman vared konid: "))
            print("mablaghe nahae: ", variz + mojodi_avalie), print()
            continue

        case "3":
            bardasht = int(
                input("mablaghe bardashti ra be hezar vared konid: "))
            if bardasht > mojodi_avalie:
                print("mojodi cafi nist!"), print()
                break
            print("mablaghe nahae: ", mojodi_avalie - bardasht), print()
            continue

        case "4":
            shomare_hesab = (input("shomare hesabe maghsad ra vared konid: "))
            if len(shomare_hesab) != 16:
                print("shomare hesab eshtebah hast!"), print()
                break
            mablaghe_enteghale_vajh = int(
                input("mablaghe enteghale vajh ra vared konid: "))
            if mojodi_avalie <= mablaghe_enteghale_vajh:
                print("mojodi kafi nist!"), print()
                break
            print("mablaghe nahae: ", mojodi_avalie - mablaghe_enteghale_vajh)

        case "5":
            print("bedrood!")
            break
