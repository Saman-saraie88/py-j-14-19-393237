





def mohasebe_hazine(masraf_list):
    """majmoe masraf, gheymat har vahed va hazine kol ra namayesh midahad

    Args:
        masraf_list (list): list masrafe mahha (kWh)
    """
    jam = 0
    for masraf in masraf_list:
        jam = jam + masraf

    if jam <= 100:
        gheymat = 500
    elif jam <= 300:
        gheymat = 1000
    else:
        gheymat = 1500

    hazine = jam * gheymat

    print("majmooe masraf:", jam, "kWh")
    print("gheymat har vahed:", gheymat, "T")
    print("hazine kol:", hazine, "T\n")