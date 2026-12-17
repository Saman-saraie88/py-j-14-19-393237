







while True:
    entekhab = input("1.shoroo azmoon \n2.namayesh natije \n3.shoroo mojadad \n4.horoj \ngozine ra entekhab konid: ")

    match entekhab:
        case "1":
            nomre = 0
            soalat = [
    "1_ khoroji print(2 + 3) chist? 1.23  2.5  3.2+3  4.khata: ",
    "2_ kodam baraye gereftan vorudi ast? 1.print  2.input  3.len  4.range: ",
    "3_ 7 // 2 chand mishavad? 1.3.5  2.4  3.3  4.1: ",
    "4_ 7 % 2 chand mishavad? 1.3  2.1  3.0  4.2: ",
    "5_ kodam baraye tekrar be tedad na moshakhas monaseb ast? 1.for  2.if  3.while  4.input: ",
    "6_ kodam baraye tekrar be tedad moshakhas monaseb ast? 1.for  2.if  3.match  4.input: ",
    "7_ khoroji print('ab' * 3) chist? 1.ababab  2.ab3  3.khata  4.aaabbb: ",
    "8_ kodam reshte ra be adad sahih tabdil mikonad? 1.str  2.float  3.int  4.bool: ",
    "9_ range(3) che adadi tolid mikonad? 1.(1 2 3)  2.(0 1 2)  3.(0 1 2 3)  4.(3): ",
    "10_ kodam alamat moghayese barabari ast? 1.=  2.==  3.=>  4.!=: ",
    "11_ baraye khoroj az halghe while az chi estefade mishavad? 1.stop  2.exit  3.break  4.end: ",
    "12_ 2 ** 3 chand mishavad? 1.6  2.5  3.8  4.9: ",
    "13_ kodam nam motaghayer motabar ast? 1.2nom  2.nom_2  3.my-nom  4.for: ",
    "14_ natije 10 > 5 and 3 > 4 chist? 1.true  2.false  3.khata  4.na malom: ",
    "15_ case _ dar match case chekar mikonad? 1.baghie halat ha ra pooshesh midahad  2.halghe ra tamam mikonad  3.khata midahad  4.motaghayer misazad: "]
            
            javab = ["2", "2", "3", "2", "3", "1", "1", "3", "2", "2", "3", "3", "2", "2", "1"]


            for i in range(len(soalat)):
                pasokh = input(soalat[i])
                print()

                if pasokh == javab[i]:
                    nomre += 2
                else:
                    nomre -= 1

            print("azmoon tamam shod. baraye didan natije gozine 2 ra bezanid")

        case "2":
            if nomre > 20:
                print("vaziat: ghabool")
            elif nomre >= 15:
                print("vaziat: niyaz be barresi")
            else:
                print("vaziat: radd")

        case "3":
            nomre = 0
            soalat = [
    "1_ khoroji print(2 + 3) chist? 1.23  2.5  3.2+3  4.khata: ",
    "2_ kodam baraye gereftan vorudi ast? 1.print  2.input  3.len  4.range: ",
    "3_ 7 // 2 chand mishavad? 1.3.5  2.4  3.3  4.1: ",
    "4_ 7 % 2 chand mishavad? 1.3  2.1  3.0  4.2: ",
    "5_ kodam baraye tekrar be tedad na moshakhas monaseb ast? 1.for  2.if  3.while  4.input: ",
    "6_ kodam baraye tekrar be tedad moshakhas monaseb ast? 1.for  2.if  3.match  4.input: ",
    "7_ khoroji print('ab' * 3) chist? 1.ababab  2.ab3  3.khata  4.aaabbb: ",
    "8_ kodam reshte ra be adad sahih tabdil mikonad? 1.str  2.float  3.int  4.bool: ",
    "9_ range(3) che adadi tolid mikonad? 1.(1 2 3)  2.(0 1 2)  3.(0 1 2 3)  4.(3): ",
    "10_ kodam alamat moghayese barabari ast? 1.=  2.==  3.=>  4.!=: ",
    "11_ baraye khoroj az halghe while az chi estefade mishavad? 1.stop  2.exit  3.break  4.end: ",
    "12_ 2 ** 3 chand mishavad? 1.6  2.5  3.8  4.9: ",
    "13_ kodam nam motaghayer motabar ast? 1.2nom  2.nom_2  3.my-nom  4.for: ",
    "14_ natije 10 > 5 and 3 > 4 chist? 1.true  2.false  3.khata  4.na malom: ",
    "15_ case _ dar match case chekar mikonad? 1.baghie halat ha ra pooshesh midahad  2.halghe ra tamam mikonad  3.khata midahad  4.motaghayer misazad: "]
            
            javab = ["2", "2", "3", "2", "3", "1", "1", "3", "2", "2", "3", "3", "2", "2", "1"]


            for i in range(len(soalat)):
                pasokh = input(soalat[i])
                print()

                if pasokh == javab[i]:
                    nomre += 2
                else:
                    nomre -= 1

            print("azmoon mojadad tamam shod. baraye didan natije gozine 2 ra bezanid")

        case _:
            break