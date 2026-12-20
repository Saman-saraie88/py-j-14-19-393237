





def kharid_adi(tedad, hazine, gheymat):
    """blite adi ra mikharad va hazine ra mohasebe mikonad

    Args:
        tedad (list): list tedade blit (adi, VIP)
        hazine (list): list hazine (adi, VIP)
        gheymat (list): list gheymate har blit (adi, VIP)
    """
    tedad[0] = int(input("tedade blit ra bego: "))
    hazine[0] = tedad[0] * gheymat[0]
    if tedad[0] > 5:
        print("shoma shamele 15% takhfif shodid")
        hazine[0] = hazine[0] * 0.85
    print("mablaghe pardakhti: ", hazine[0], "T")
    print()