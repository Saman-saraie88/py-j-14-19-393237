




import random


def khali_kardan(jadval, tedad):
    """tedadi khone tasadofi ro khali mikone.

    Args:
        jadval (list): jadval 9dar9 sodoko
        tedad (int): tedad khonehaee ke bayad khali shavand
    """
    shomaresh = 0
    while True:
        if shomaresh == tedad:
            break
        radif = random.randint(0, 8)
        soton = random.randint(0, 8)
        if jadval[radif][soton] != 0:
            jadval[radif][soton] = 0
            shomaresh += 1