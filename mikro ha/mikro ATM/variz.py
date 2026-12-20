





def variz_vajh(mojodi):
    """Mablaghi ra be mojodi ezafe mikonad

    Args:
        mojodi (list): listi ke mojodi dar khaneye sefr an ast
    """
    variz = int(input("mablaghe varizi ra be hezar toman vared konid: "))
    if variz < 0:
        print("eshtebah vared kardid")
    else:
        mojodi[0] += variz
        print(f"mablaghe nahae: {mojodi[0]}")
        print()