



def namayesh_jadval(jadval):
    """jadval sodoko ro ba khathaye joda konande chap mikone.

    Args:
        jadval (list): jadval 9dar9 sodoko
    """
    for radif in range(9):
        if radif == 3 or radif == 6:
            print("-"*20)
        khat = ""
        for soton in range(9):
            if soton == 3 or soton == 6:
                khat = khat + "| "
            if jadval[radif][soton] == 0:
                khat = khat + ". "
            else:
                khat = khat + str(jadval[radif][soton]) + " "
        print(khat)