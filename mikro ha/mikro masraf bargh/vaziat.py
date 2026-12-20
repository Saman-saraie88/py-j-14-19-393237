





def namayesh_vaziat(masraf_list):
    """majmoe masraf va vaziate an (kam, motevaset, ziad) ra namayesh midahad

    Args:
        masraf_list (list): list masrafe mahha (kWh)
    """
    jam = 0
    for masraf in masraf_list:
        jam = jam + masraf

    print("majmooe masraf:", jam, "kWh")

    if jam <= 100:
        print("vaziate masraf: kam\n")
    elif jam <= 300:
        print("vaziate masraf: motevaset\n")
    else:
        print("vaziate masraf: ziad\n")