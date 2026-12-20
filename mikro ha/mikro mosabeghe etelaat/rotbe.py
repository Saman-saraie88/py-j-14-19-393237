





def namayesh_rotbe(emtiazha):
    """rotbe karbar ra bar asase majmoe emtiaz namayesh midahad

    Args:
        emtiazha (list): list emtiaz (joghrafi, tarikh)
    """
    emtiaz = emtiazha[0] + emtiazha[1]
    if emtiaz >= 180:
        print("rotbe shoma: 1")
    elif 180 > emtiaz >= 160:
        print("rotbe shoma: 2")
    elif 160 > emtiaz >= 140:
        print("rotbe shoma: 3")
    elif 140 > emtiaz >= 120:
        print("rotbe shoma: 4")
    elif 120 > emtiaz >= 100:
        print("rotbe shoma: 5")
    elif 100 > emtiaz >= 80:
        print("rotbe shoma: 6")
    elif 80 > emtiaz >= 60:
        print("rotbe shoma: 7")
    elif 60 > emtiaz >= 40:
        print("rotbe shoma: 8")
    elif 40 > emtiaz >= 20:
        print("rotbe shoma: 9")
    else:
        print("rotbe shoma: 10")