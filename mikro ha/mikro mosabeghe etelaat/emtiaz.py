






def moshahede_emtiaz(emtiazha):
    """emtiazhaye joghrafi, tarikh ya majmoe an ha ra namayesh midahad

    Args:
        emtiazha (list): list emtiaz (joghrafi, tarikh)
    """
    while True:
        mohasebe_emtiaz = input("1.moshahede emtiazat aval \n2.moshahede emtiazat dovom \n3.jam emtiaz \n4.khoroj \nentekhab konid: ")
        match mohasebe_emtiaz:
            case "1":
                print(f"emtiaz marbot joghrafi: {emtiazha[0]}")
            case "2":
                print(f"emtiaz marbot tarikh: {emtiazha[1]}")
            case "3":
                print(f"emtiaz kol shoma: {emtiazha[0] + emtiazha[1]}")
            case _:
                break