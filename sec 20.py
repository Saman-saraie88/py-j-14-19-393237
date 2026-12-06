

mojoodi = 0
tolid_kol = 0
foroosh_kol = 0
daramad_kol = 0
hazine_tolid_kol = 0

hazine_har_mahsool = 50
gheimat_foroosh = 80

while True:

    entekhab = input("1.tolid mahsool \n2.foroosh mahsool \n3.barresi mojoodi anbar \n4.mohasebe daramad \n5.mohasebe hazine tolid \n6.gozaresh haftegi \n7.khoroj \ngozine ra entekhab konid: ")

    match entekhab:
        case "1":
            tedad_tolid = int(input("tedad tolid ra vared konid: "))
            if tedad_tolid <= 0:
                print("tedad tolid bayad bozorgtar az sefr bashad.")
            else:
                mojoodi += tedad_tolid
                tolid_kol += tedad_tolid
                hazine_in_tolid = hazine_har_mahsool * tedad_tolid
                hazine_tolid_kol += hazine_in_tolid
                print(
                    f"{tedad_tolid} mahsool ba movafaghiat tolid shod , hazine tolid: {hazine_in_tolid} hezar toman")

        case "2":
            tedad_foroosh = int(input("tedad foroosh ra vared konid: "))
            if tedad_foroosh <= 0:
                print("tedad foroosh bayad bozorgtar az sefr bashad.")
            elif tedad_foroosh > mojoodi:
                print("mojoodi anbar kafi nist.")
            else:
                mojoodi -= tedad_foroosh
                foroosh_kol += tedad_foroosh
                daramad_in_foroosh = gheimat_foroosh * tedad_foroosh
                daramad_kol += daramad_in_foroosh
                print(
                    f"{tedad_foroosh} mahsool ba movafaghiat forookhte shod , daramad: {daramad_in_foroosh} hezar toman")

        case "3":
            print(f"mojoodi anbar: {mojoodi} tedad mahsool")

        case "4":
            print(f"daramad kol: {daramad_kol} hezar toman")

        case "5":
            print(f"hazine tolid kol: {hazine_tolid_kol} hezar toman")

        case "6":
            print("gozaresh haftegi: ")
            majmoo_tolid_hafte = 0
            majmoo_foroosh_hafte = 0
            for i in range(1, 8):
                print(f"rooz {i}: ")
                gozaresh_tolid = int(input("tedad tolid ro bego: "))
                majmoo_tolid_hafte += gozaresh_tolid
                gozaresh_foroosh = int(input("tedad foroosh ro bego: "))
                majmoo_foroosh_hafte += gozaresh_foroosh
            gozaresh_nahaie1 = majmoo_tolid_hafte * hazine_har_mahsool
            gozaresh_nahaie2 = majmoo_foroosh_hafte * gheimat_foroosh
            gozaresh_sood_zarar = gozaresh_nahaie2 - gozaresh_nahaie1
            print(
                f"gozaresh haftegi: \nmeghdar hazine baraye tolid mahsol in hafte: {gozaresh_nahaie1}000 milion toman \nmeghdar daramad hasel az forosh in hafte: {gozaresh_nahaie2}000 milion toman \nmeghdar sood/zarar: {gozaresh_sood_zarar}000 milion toman")

        case _:
            break
