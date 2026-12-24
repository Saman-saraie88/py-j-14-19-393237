






import random


def zaman_daro(sabt_zaman_daro):
    """baraye har salmand saate masrafe daro ro sabt mikone.

    Args:
        sabt_zaman_daro (list): list salmandan baraye sabte zamane daro
    """
    if len(sabt_zaman_daro) == 0:
        print("salmandi baraye sabt zaman daro vojod nadare")
        print()
    else:
        for i in range(len(sabt_zaman_daro)):
            sabt_salmand = random.choice(sabt_zaman_daro)
            print("moshakhasate salmand:\n", sabt_salmand)
            zamane_daro = int(input("yek saate az 0 ta 23 baraye masraf daro in salmand moshakhas konid: "))
            if 0 <= zamane_daro <= 23:
                print(f"salmand ba moshakhasate: {sabt_salmand}, dar saate: {zamane_daro}, daro ra masraf khahad kard.")
                sabt_zaman_daro.remove(sabt_salmand)
                print()
            else:
                print("zamane sabt shode na motabar ast\ndobare talash konid")
                print()
                break