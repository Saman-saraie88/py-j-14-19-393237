





def bardasht_vajh(mojodi):
    """Mablaghi ra az mojodi kam mikonad

    Args:
        mojodi (list): listi ke mojodi dar khaneye sefr an ast
    """
    bardasht = int(input("mablaghe bardashti ra be hezar vared konid: "))
    if bardasht > mojodi[0] or bardasht < 0:
        print("mojodi cafi nist!")
        print()
    else:
        mojodi[0] -= bardasht
        print(f"mablaghe nahae: {mojodi[0]}")
        print()