





def namayesh_natije(nomre):
    """vaziate karbar (ghabool, niyaz be barresi, radd) ra namayesh midahad

    Args:
        nomre (int): nomreye karbar dar azmon
    """
    if nomre > 20:
        print("vaziat: ghabool")
    elif nomre >= 15:
        print("vaziat: niyaz be barresi")
    else:
        print("vaziat: radd")