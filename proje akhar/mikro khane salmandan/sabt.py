





def sabt_daro(esm, sen, salmandan, sabt_zaman_daro, sabt_zaman_poshak, nam_daroha):
    """daroye salmand ro az menu migire va salmand ra sabt mikone.

    Args:
        esm (str): esme salmand
        sen (int): sene salmand
        salmandan (list): list hame salmandan
        sabt_zaman_daro (list): list salmandan baraye sabte zamane daro
        sabt_zaman_poshak (list): list salmandan baraye sabte zamane poshak
        nam_daroha (list): list name daroha
    """
    while True:
        menu_daro = input("1.daro haye mojod \n2.daro haye khas \n3.salmand daro nadarad \n4.khoroj \nyeki az gozine ha ro entekhab konid: ")
        match menu_daro:
            case "1":
                print("agar daroye salmand mojod bod an ra entekhab konid\ndar gheir in sorat az ghesmat 'daro haye khas' eghdam konid.")
                print()
                for i in range(len(nam_daroha)):
                    print(f"{i+1}.{nam_daroha[i]}")
                shomare_daro = int(input("shomare daro ra vared konid: "))
                if 1 <= shomare_daro <= len(nam_daroha):
                    print("daroye morede nazar ba movafaghiat sabt shod")
                    daro_entekhabi = nam_daroha[shomare_daro - 1]
                    salmande_jadid = [esm, sen, daro_entekhabi]
                    salmandan.append(salmande_jadid)
                    sabt_zaman_daro.append(salmande_jadid)
                    sabt_zaman_poshak.append(salmande_jadid)
                    print()
                    break
                else:
                    print("shomare entekhabi eshtebahe")
                    continue

            case "2":
                daro_khas = input("name daroe salmand ra vared konid: ")
                if len(daro_khas) > 0:
                    print("daro ba movafaghiat sabt shod")
                    salmande_jadid = [esm, sen, daro_khas]
                    salmandan.append(salmande_jadid)
                    sabt_zaman_daro.append(salmande_jadid)
                    sabt_zaman_poshak.append(salmande_jadid)
                    print()
                    break
                else:
                    print("name daro eshtebah hast")
                    continue

            case "3":
                print("salmand bedone daro sabt shod\n")
                salmande_jadid = [esm, sen, "daro nadarad"]
                salmandan.append(salmande_jadid)
                sabt_zaman_poshak.append(salmande_jadid)
                break

            case "4":
                print("sabt salmand laghv shod")
                break

            case _:
                print("gozine eshtebah ast.")
                continue


def sabt_salmand(salmandan, sabt_zaman_daro, sabt_zaman_poshak, nam_daroha):
    """esm va sene salmand ro barresi mikone va agar motabar bod, daro ra sabt mikone.

    Args:
        salmandan (list): list hame salmandan
        sabt_zaman_daro (list): list salmandan baraye sabte zamane daro
        sabt_zaman_poshak (list): list salmandan baraye sabte zamane poshak
        nam_daroha (list): list name daroha
    """
    if len(salmandan) >= 50:
        print("zarfiat pore")
    else:
        esm = input("esm salmand ra vared konid: ")
        if esm.isdigit() == True or len(esm) < 3:
            print("esm eshtebah ast!")
            print()
        else:
            sen = int(input("sen salmand ra vared konid: "))
            if sen < 60 or sen > 120:
                print("sen mojaz nist")
                print()
            else:
                print("esm va sen ghabol shod\nhala daroe salmand ra bayad sabt konid\n")
                sabt_daro(esm, sen, salmandan, sabt_zaman_daro, sabt_zaman_poshak, nam_daroha)