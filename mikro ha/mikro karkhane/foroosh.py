





def foroosh_mahsool(foroosh_kol, mojoodi, gheimat_foroosh):
    """tedad mahsoole forookhte shode ra sabt mikonad

    Args:
        foroosh_kol (list): list tedade foroosh har bar
        mojoodi (int): mojoodi feli anbar
        gheimat_foroosh (int): gheimat foroosh yek mahsool (hezar toman)
    """
    tedad_foroosh = int(input("tedad foroosh ra vared konid: "))
    if tedad_foroosh <= 0:
        print("tedad foroosh bayad bozorgtar az sefr bashad.")
    elif tedad_foroosh > mojoodi:
        print("mojoodi anbar kafi nist.")
    else:
        foroosh_kol.append(tedad_foroosh)
        print(f"{tedad_foroosh} mahsol forookhte shod, daramad: {tedad_foroosh * gheimat_foroosh} hezar toman")