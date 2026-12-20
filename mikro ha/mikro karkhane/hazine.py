





def mohasebe_hazine(tolid_kol, hazine_har_mahsool):
    """hazine kole tolid ra namayesh midahad

    Args:
        tolid_kol (list): list tedade tolid har bar
        hazine_har_mahsool (int): hazine tolid yek mahsool (hezar toman)
    """
    print(f"hazine tolid kol: {sum(tolid_kol) * hazine_har_mahsool} hezar toman")