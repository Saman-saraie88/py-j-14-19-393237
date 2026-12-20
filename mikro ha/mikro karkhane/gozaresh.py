





def gozaresh_haftegi(hazine_har_mahsool, gheimat_foroosh):
    """tolid va foroosh 7 rooz ra migirad va gozaresh sood ya zarar midahad

    Args:
        hazine_har_mahsool (int): hazine tolid yek mahsool (hezar toman)
        gheimat_foroosh (int): gheimat foroosh yek mahsool (hezar toman)
    """
    tolid_hafte = []
    forosh_hafte = []
    for i in range(1, 8):
        print(f"rooz {i}: ")
        tolid_hafte.append(int(input("tedad tolid ro bego: ")))
        forosh_hafte.append(int(input("tedad foroosh ro bego: ")))
    hazine_hafte = sum(tolid_hafte) * hazine_har_mahsool
    daramad_hafte = sum(forosh_hafte) * gheimat_foroosh
    print(f"hazine: {hazine_hafte} hezar toman \ndaramad: {daramad_hafte} hezar toman \nsood/zarar: {daramad_hafte - hazine_hafte} hezar toman")