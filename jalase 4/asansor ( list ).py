




tabagheh_felli = 0
harekat = []

while True:

    entekhab = input("1.entekhab tabagheh \n2.namayesh tabagheh felli \n3.bazgasht be tabagheh sefr \n4.khorooj \ngozine ra vared konid: ")

    match entekhab:
        case "1":
            maghsad = int(input("tabagheh maghsad ra vared konid: "))
            if maghsad < 0 or maghsad > 10:
                print("maghsad eshtebah ast")
            elif maghsad == tabagheh_felli:
                print("shoma dar in tabagheh hastid")
            elif maghsad > tabagheh_felli:
                for tabagheh in range(tabagheh_felli + 1, maghsad + 1):
                    print("asansor reside be tabagheh", tabagheh)
                    harekat.append(tabagheh)
                tabagheh_felli = maghsad
            else:
                for tabagheh in range(tabagheh_felli - 1, maghsad - 1, -1):
                    print("asansor reside be tabagheh", tabagheh)
                    harekat.append(tabagheh)
                tabagheh_felli = maghsad

        case "2":
            print("tabagheh felli:", tabagheh_felli)

        case "3":
            if tabagheh_felli == 0:
                print("asansor dar tabagheh sefr gharar darad")
            else:
                for tabagheh in range(tabagheh_felli - 1, -1, -1):
                    print("asansor reside be tabagheh", tabagheh)
                    harekat.append(tabagheh)
                tabagheh_felli = 0

        case "4":
            print("tabagheh haye tey shode:", harekat)
            print("tedad kol harekat haye asansor:", len(harekat))
            print("khodahafez!")
            break

        case _:
            print("gozine eshtebah ast")