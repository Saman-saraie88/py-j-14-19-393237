

nam_mahsulat = ["shir", "mast", "panir", "asal", "kare"]
gheymat_mahsulat = [60, 50, 60, 110, 80]

nam_mahsol = []
tedad_mahsol = []

kif_pul = 500
majmoe_kharid = 0

while True:

    entekhab = input("1.namayesh mahsulat \n2.kharid mahsul \n3.namayesh sabad kharid \n4.namayesh mojudi kif pul \n5.khoruj \nshomare mored nazar ra entekhab konid: ")

    match entekhab:
        case "1":
            for i in range(len(nam_mahsulat)):
                print(nam_mahsulat[i],
                      ":", gheymat_mahsulat[i], "T")

        case "2":
            gheimat_kol = 0
            nam = input("nam mahsul: ")
            tedad = int(input("tedad: "))          
            for i in range (len(nam_mahsulat)):
                if nam == nam_mahsulat[i] :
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

        case "3":
            if len(nam_mahsol) == 0:
                print("sabad kharid khali ast.")
            else:
                print(nam_mahsol)
                print(tedad_mahsol)

        case "4":
            print(f"mojudi kif pul:{kif_pul}T")

        case _:
            break
