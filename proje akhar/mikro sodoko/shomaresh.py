




tedad_khali = 0


def shomaresh_khali(jadval):
    """tedad khonehaye khali jadval ro mishomare va dar tedad_khali mirize.

    Args:
        jadval (list): jadval 9dar9 sodoko
    """    
    global tedad_khali
    tedad_khali = 0
    for radif in range(9):
        for soton in range(9):
            if jadval[radif][soton] == 0:
                tedad_khali += 1