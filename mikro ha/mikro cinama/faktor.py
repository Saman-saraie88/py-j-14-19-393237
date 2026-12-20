





def namayesh_faktor(nam, tedad, hazine):
    """faktore kharide blit ra namayesh midahad

    Args:
        nam (list): list name blitha (adi, VIP)
        tedad (list): list tedade blit (adi, VIP)
        hazine (list): list hazine (adi, VIP)
    """
    print("faktore shoma: \n")
    jam_belit = hazine[0] + hazine[1]
    for i in range(2):
        print(f"tedad blite {nam[i]}: {tedad[i]}")
        print(f"hazine blite {nam[i]}: {hazine[i]} T")
    print(f"jam kol: {jam_belit} T")