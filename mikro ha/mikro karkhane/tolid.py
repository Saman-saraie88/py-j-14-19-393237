





def tolid_mahsool(tolid_kol, hazine_har_mahsool):
    """tedad mahsoole tolid shode ra sabt mikonad

    Args:
        tolid_kol (list): list tedade tolid har bar
        hazine_har_mahsool (int): hazine tolid yek mahsool (hezar toman)
    """
    tedad_tolid = int(input("tedad tolid ra vared konid: "))
    if tedad_tolid <= 0:
        print("tedad tolid bayad bozorgtar az sefr bashad.")
    else:
        tolid_kol.append(tedad_tolid)
        print(f"{tedad_tolid} mahsol tolid shod, hazine tolid: {tedad_tolid * hazine_har_mahsool} hezar toman")