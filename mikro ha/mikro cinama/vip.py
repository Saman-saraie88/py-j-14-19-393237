





def kharid_vip(tedad, hazine, gheymat):
    """blite VIP ra mikharad va hazine ra mohasebe mikonad

    Args:
        tedad (list): list tedade blit (adi, VIP)
        hazine (list): list hazine (adi, VIP)
        gheymat (list): list gheymate har blit (adi, VIP)
    """
    tedad[1] = int(input("tedade blit ra bego: "))
    hazine[1] = tedad[1] * gheymat[1]
    if tedad[1] > 5:
        print("shoma shamele 15% takhfif shodid")
        hazine[1] = hazine[1] * 0.85
    print("mablaghe pardakhti: ", hazine[1], "T")
    print()