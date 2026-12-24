






import random


def zaman_poshak(sabt_zaman_poshak):
    """baraye har salmand saate avaz kardane poshak ro sabt mikone.

    Args:
        sabt_zaman_poshak (list): list salmandan baraye sabte zamane poshak
    """
    if len(sabt_zaman_poshak) == 0:
        print("salmandi baraye sabt zamane avaz kardan poshak vojod nadare")
        print()
    else:
        for i in range(len(sabt_zaman_poshak)):
            sabt_salmand = random.choice(sabt_zaman_poshak)
            print("moshakhasate salmand:\n", sabt_salmand)
            zamane_poshak = int(input("yek saate az 0 ta 23 baraye avaz kardane poshake in salmand moshakhas konid: "))
            if 0 <= zamane_poshak <= 23:
                print(f"salmand ba moshakhasate: {sabt_salmand}, dar saate: {zamane_poshak}, poshak avaz khahad kard.")
                sabt_zaman_poshak.remove(sabt_salmand)
                print()
            else:
                print("zamane sabt shode na motabar ast\ndobare talash konid")
                print()
                break