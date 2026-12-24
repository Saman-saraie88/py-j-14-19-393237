



def gozashtan_adad(jadval):
    """radif, soton va adad ra migire, ghavanin ra check mikone va adad ro mizare.

    Args:
        jadval (list): jadval 9dar9 sodoko
    """   
    while True:
        radif = int(input("shomare radif ro bego: "))
        soton = int(input("shomare soton ro bego: "))
        adad = int(input("yek adad az 1 ta 9 bego: "))
        if radif < 1 or radif > 9 or soton < 1 or soton > 9 or adad < 1 or adad > 9:
            print("hame adad ha bayad bein 1 ta 9 bashand")
            continue

        radif = radif - 1
        soton = soton - 1
        khata = ""
        if jadval[radif][soton] != 0:
            khata = "in khoneh pore"
        if khata == "":
            for i in range(9):
                if jadval[radif][i] == adad:
                    khata = "in adad dar radif hast"
        if khata == "":
            for i in range(9):
                if jadval[i][soton] == adad:
                    khata = "in adad dar soton hast"

        if khata == "":
            if radif < 3:
                shoroe_radif = 0
            elif radif < 6:
                shoroe_radif = 3
            else:
                shoroe_radif = 6
            if soton < 3:
                shoroe_soton = 0
            elif soton < 6:
                shoroe_soton = 3
            else:
                shoroe_soton = 6

            for i in range(3):
                for j in range(3):
                    if jadval[shoroe_radif + i][shoroe_soton + j] == adad:
                        khata = "in adad dar moraba kochak hast"

        if khata != "":
            print("nemishe gozasht:", khata)
            continue
        break

    jadval[radif][soton] = adad
    print("adad gozashte shod")