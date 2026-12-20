





import asansor


def bazgasht_sefr():
    """asansor ra be tabagheh sefr bar migardanad."""
    if asansor.tabagheh_felli == 0:
        print("asansor dar tabagheh sefr gharar darad")
    else:
        for tabagheh in range(asansor.tabagheh_felli - 1, -1, -1):
            print("asansor reside be tabagheh", tabagheh)
            asansor.harekat.append(tabagheh)
        asansor.tabagheh_felli = 0