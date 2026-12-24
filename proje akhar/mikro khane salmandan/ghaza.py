





def sobhane(esme_salmand, sefareshat_ghaza):
    """sefareshe sobhane ro az menu migire va sabt mikone.

    Args:
        esme_salmand (str): esme salmand
        sefareshat_ghaza (list): list sefareshate ghaza
    """    
    while True:
        menu_sobhane = input("1.panir,khiar,goje \n2.tokhme morgh ab paz \n3.kare,asal \n4.khoroj\nsefareshe khod ra vared konid: ")
        match menu_sobhane:
            case "1":
                nam_ghaza = "panir, khiar, goje"
            case "2":
                nam_ghaza = "tokhme morgh ab paz"
            case "3":
                nam_ghaza = "kare, asal"
            case "4":
                break
            case _:
                print("gozine eshtebah ast")
                continue
        sefareshat_ghaza.append([esme_salmand, "sobhane", nam_ghaza])
        print(f"sefaresh {nam_ghaza} baraye {esme_salmand} sabt shod.\n")
        break


def nahar(esme_salmand, sefareshat_ghaza):
    """sefareshe nahar ro az menu migire va sabt mikone.

    Args:
        esme_salmand (str): esme salmand
        sefareshat_ghaza (list): list sefareshate ghaza
    """
    while True:
        menu_nahar = input("1.koko sabzi \n2.joje \n3.ash \n4.khoroj\nsefareshe khod ra vared konid: ")
        match menu_nahar:
            case "1":
                nam_ghaza = "koko sabzi"
            case "2":
                nam_ghaza = "joje"
            case "3":
                nam_ghaza = "ash"
            case "4":
                break
            case _:
                print("gozine eshtebah ast")
                continue
        sefareshat_ghaza.append([esme_salmand, "nahar", nam_ghaza])
        print(f"sefaresh {nam_ghaza} baraye {esme_salmand} sabt shod.\n")
        break


def sham(esme_salmand, sefareshat_ghaza):
    """sefareshe sham ro az menu migire va sabt mikone.

    Args:
        esme_salmand (str): esme salmand
        sefareshat_ghaza (list): list sefareshate ghaza
    """
    while True:
        menu_sham = input("1.soop shir \n2.soop joo \n3.adasi \n4.khoroj\nsefareshe khod ra vared konid: ")
        match menu_sham:
            case "1":
                nam_ghaza = "soop shir"
            case "2":
                nam_ghaza = "soop joo"
            case "3":
                nam_ghaza = "adasi"
            case "4":
                break
            case _:
                print("gozine eshtebah ast")
                continue
        sefareshat_ghaza.append([esme_salmand, "sham", nam_ghaza])
        print(f"sefaresh {nam_ghaza} baraye {esme_salmand} sabt shod.\n")
        break


def menu_ghaza(esme_salmand, sefareshat_ghaza):
    """menuye vade haye ghaza ra namayesh mide.

    Args:
        esme_salmand (str): esme salmand
        sefareshat_ghaza (list): list sefareshate ghaza
    """
    while True:
        menu = input("1.sobhane \n2.nahar \n3.sham \n4.khoroj \nyeki az gozine haro entekhab konid: ")
        match menu:
            case "1":
                sobhane(esme_salmand, sefareshat_ghaza)
            case "2":
                nahar(esme_salmand, sefareshat_ghaza)
            case "3":
                sham(esme_salmand, sefareshat_ghaza)
            case "4":
                break
            case _:
                print("gozine eshtebah ast")
                continue


def sefaresh_ghaza(salmandan, sefareshat_ghaza):
    """salmand ra entekhab mikone va menuye ghaza ro barsh baz mikone.

    Args:
        salmandan (list): list hame salmandan
        sefareshat_ghaza (list): list sefareshate ghaza
    """
    if len(salmandan) == 0:
        print("salmandi baraye sefaresh ghaza vojod nadare")
        print()
    else:
        for i in range(len(salmandan)):
            print(f"{i+1}.{salmandan[i][0]}")
        shomare_salmand = int(input("shomare salmande morde nazar ra vared konid: "))
        if shomare_salmand < 1 or shomare_salmand > len(salmandan):
            print("shomare eshtebah ast")
            print()
        else:
            esme_salmand = salmandan[shomare_salmand - 1][0]
            menu_ghaza(esme_salmand, sefareshat_ghaza)