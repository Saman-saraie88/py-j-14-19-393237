







nam_mahsulat = ["shir", "mast", "panir", "asal", "kare"]
gheymat_mahsulat = [60, 50, 60, 110, 80]
nam_mahsol = []
tedad_mahsol = []
kif_pul = 500
majmoe_kharid = 0

def kharid():
    global kif_pul, majmoe_kharid
    gheimat_kol = 0
    nam = input("nam mahsul: ")
    tedad = int(input("tedad: "))
    for i in range(len(nam_mahsulat)):
        if nam == nam_mahsulat[i]:
            gheimat_kol = tedad * gheymat_mahsulat[i]

    if tedad <= 0:
        print("tedad bayad bishtar az sefr bashad!")
    elif gheimat_kol == 0:
        print("in mahsol mojod nist")
    elif kif_pul < gheimat_kol:
        print("mojodi kafi nist")
    else:
        print("kharid anjam shod")
        kif_pul -= gheimat_kol
        majmoe_kharid += gheimat_kol
        nam_mahsol.append(nam)
        tedad_mahsol.append(tedad)