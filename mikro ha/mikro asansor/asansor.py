





tabagheh_felli = 0
harekat = []


def entekhab_tabagheh():
    """tabagheh maghsad ra migirad va asansor ra be an mibarad"""
    global tabagheh_felli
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