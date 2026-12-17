






tolid_kol = []
foroosh_kol = []

hazine_har_mahsool = 50
gheimat_foroosh = 80

while True:

    entekhab = input("1.tolid mahsool \n2.foroosh mahsool \n3.barresi mojoodi anbar \n4.mohasebe daramad \n5.mohasebe hazine tolid \n6.gozaresh haftegi \n7.khoroj \ngozine ra entekhab konid: ")

    mojoodi = sum(tolid_kol) - sum(foroosh_kol)

    match entekhab:
        case "1":
            tedad_tolid = int(input("tedad tolid ra vared konid: "))
            if tedad_tolid <= 0:
                print("tedad tolid bayad bozorgtar az sefr bashad.")
            else:
                tolid_kol.append(tedad_tolid)
                print(f"{tedad_tolid} mahsool tolid shod, hazine tolid: {tedad_tolid * hazine_har_mahsool} hezar toman")

        case "2":
            tedad_foroosh = int(input("tedad foroosh ra vared konid: "))
            if tedad_foroosh <= 0:
                print("tedad foroosh bayad bozorgtar az sefr bashad.")
            elif tedad_foroosh > mojoodi:
                print("mojoodi anbar kafi nist.")
            else:
                foroosh_kol.append(tedad_foroosh)
                print(f"{tedad_foroosh} mahsool forookhte shod, daramad: {tedad_foroosh * gheimat_foroosh} hezar toman")

        case "3":
            print(f"mojoodi anbar: {mojoodi} tedad mahsool")

        case "4":
            print(f"daramad kol: {sum(foroosh_kol) * gheimat_foroosh} hezar toman")

        case "5":
            print(f"hazine tolid kol: {sum(tolid_kol) * hazine_har_mahsool} hezar toman")

        case "6":
            tolid_hafte = []
            foroosh_hafte = []
            for i in range(1, 8):
                print(f"rooz {i}: ")
                tolid_hafte.append(int(input("tedad tolid ro bego: ")))
                foroosh_hafte.append(int(input("tedad foroosh ro bego: ")))
            hazine_hafte = sum(tolid_hafte) * hazine_har_mahsool
            daramad_hafte = sum(foroosh_hafte) * gheimat_foroosh
            print(f"hazine: {hazine_hafte} hezar toman \ndaramad: {daramad_hafte} hezar toman \nsood/zarar: {daramad_hafte - hazine_hafte} hezar toman")

        case _:
            break