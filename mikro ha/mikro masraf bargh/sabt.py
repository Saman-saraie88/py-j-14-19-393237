





def sabt_masraf(masraf_list):
    """masrafe mahane bargh ra az karbar migirad va dar list sabt mikonad

    Args:
        masraf_list (list): list masrafe mahha (kWh)
    """
    tedad_mah = int(input("tedad mah masrafi ra vared konid: "))

    for i in range(1, tedad_mah + 1):
        masraf = int(input(f"masraf mah {i} (kWh): "))
        masraf_list.append(masraf)

    print("masraf ba movafaghiat sabt shod!")
    print()