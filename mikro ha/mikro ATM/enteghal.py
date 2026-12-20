





def enteghal_vajh(mojodi):
    """Shomare hesab ra barresi karde va vajh montaghel mikonad

    Args:
        mojodi (list): listi ke mojodi dar khaneye sefr an ast
    """
    shomare_hesab = input("shomare hesabe maghsad ra vared konid: ")
    if len(shomare_hesab) != 16:
        print("shomare hesab eshtebah hast!")
        print()
    else:
        mablaghe_enteghale_vajh = int(input("mablaghe enteghale vajh ra vared konid: "))
        if mojodi[0] <= mablaghe_enteghale_vajh or mablaghe_enteghale_vajh < 0:
            print("mojodi kafi nist!")
            print()
        else:
            mojodi[0] -= mablaghe_enteghale_vajh
            print(f"enteghale vajh ba movafaghiat anjam shod \nmablaghe nahae: {mojodi[0]}")