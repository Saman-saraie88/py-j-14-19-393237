








mojodi_avalie = [5000000]


while True:
    ATM = input("1.moshahede mojodi \n2.variz \n3.bardasht vajh \n4.enteghale vajh \n5.khoroj \nkodam gozine? ")
    match ATM:
        case "1":
            print(f"mojodi: {mojodi_avalie[0]}"), print()
            

        case "2":
            variz = int(input("mablaghe varizi ra be hezar toman vared konid: "))
            if variz < 0:
                print("eshtebah vared kardid")
            else:
                mojodi_avalie[0] += variz
                print(f"mablaghe nahae: {mojodi_avalie[0]}"), print()
            

        case "3":
            bardasht = int(input("mablaghe bardashti ra be hezar vared konid: "))
            if bardasht > mojodi_avalie[0] or bardasht < 0:
                print("mojodi cafi nist!"), print()
                
            else:
                mojodi_avalie[0] -= bardasht
                print(f"mablaghe nahae: {mojodi_avalie[0]}"), print()
                

        case "4":
            shomare_hesab = (input("shomare hesabe maghsad ra vared konid: "))
            if len(shomare_hesab) != 16:
                print("shomare hesab eshtebah hast!"), print()
            else:
                mablaghe_enteghale_vajh = int(input("mablaghe enteghale vajh ra vared konid: "))         
                if mojodi_avalie[0] <= mablaghe_enteghale_vajh or mablaghe_enteghale_vajh < 0:
                    print("mojodi kafi nist!"), print()
                
                else:
                    mojodi_avalie[0] -= mablaghe_enteghale_vajh
                    print(f"enteghale vajh ba movafaghiat anjam shod \nmablaghe nahae: {mojodi_avalie[0]}")

        case _:
            break
