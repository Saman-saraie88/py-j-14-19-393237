







nomre = 0


while True:

    entekhab = input(
        "1.shoroo azmoon \n2.namayesh natije \n3.shoroo mojadad \n4.horoj \ngozine ra entekhab konid: ")
    match entekhab:
        case "1":

            for i in range(1, 16):

                q1 = int(
                    input("1_ khoroji print(2 + 3) chist? 1.23  2.5  3.2+3  4.khata: "))
                print()
                if q1 == 2:
                    nomre += 2
                else:
                    nomre -= 1

                q2 = int(input(
                    "2_ kodam baraye gereftan vorudi ast? 1.print  2.input  3.len  4.range: "))
                print()
                if q2 == 2:
                    nomre += 2
                else:
                    nomre -= 1

                q3 = int(
                    input("3_ 7 // 2 chand mishavad? 1. 3.5  2. 4   3. 3  4. 1: "))
                print()
                if q3 == 3:
                    nomre += 2
                else:
                    nomre -= 1

                q4 = int(
                    input("4_ 7 % 2 chand mishavad? 1. 3  2. 1  3. 0  4. 2: "))
                print()
                if q4 == 2:
                    nomre += 2
                else:
                    nomre -= 1

                q5 = int(input(
                    "5_ kodam baraye tekrar be tedad na moshakhas monaseb ast? 1.for  2.if  3.while  4.input: "))
                print()
                if q5 == 3:
                    nomre += 2
                else:
                    nomre -= 1

                q6 = int(input(
                    "6_ kodam baraye tekrar be tedad moshakhas monaseb ast? 1.for  2.if  3.match  4.input: "))
                print()
                if q6 == 1:
                    nomre += 2
                else:
                    nomre -= 1

                q7 = int(input(
                    "7_ khoroji print('ab' * 3) chist? 1.ababab  2.ab3  3.khata  4.aaabbb: "))
                print()
                if q7 == 1:
                    nomre += 2
                else:
                    nomre -= 1

                q8 = int(input(
                    "8_ kodam reshte ra be adad sahih tabdil mikonad? 1.str  2.float  3.int  4.bool: "))
                print()
                if q8 == 3:
                    nomre += 2
                else:
                    nomre -= 1

                q9 = int(input(
                    "9_ range(3) che adadi tolid mikonad? 1.(1 2 3)  2.(0 1 2)  3.(0 1 2 3)  4.(3): "))
                print()
                if q9 == 2:
                    nomre += 2
                else:
                    nomre -= 1

                q10 = int(
                    input("10_ kodam alamat moghayese barabari ast? 1.=  2.==  3.=>  4.!=: "))
                print()
                if q10 == 2:
                    nomre += 2
                else:
                    nomre -= 1

                q11 = int(input(
                    "11_ baraye khoroj az halghe while az chi estefade mishavad? 1.stop  2.exit  3.break  4.end: "))
                print()
                if q11 == 3:
                    nomre += 2
                else:
                    nomre -= 1

                q12 = int(
                    input("12_ 2 ** 3 chand mishavad? 1.6ta  2.5ta  3.8ta  4.9ta: "))
                print()
                if q12 == 3:
                    nomre += 2
                else:
                    nomre -= 1

                q13 = int(input(
                    "13_ kodam nam motaghayer motabar ast? 1.2nom  2.nom_2  3.my-nom  4.for: "))
                print()
                if q13 == 2:
                    nomre += 2
                else:
                    nomre -= 1

                q14 = int(input(
                    "14_ natije 10 > 5 and 3 > 4 chist? 1.true  2.false 3.khata 4.na malom: "))
                print()
                if q14 == 2:
                    nomre += 2
                else:
                    nomre -= 1

                q15 = int(input(
                    "15_ case _ dar match case chekar mikonad? 1.baghie halat ha ra pooshesh midahad  2.halghe ra tamam mikonad  3.khata midahad  4.motaghayer misazad: "))
                print()
                if q15 == 2:
                    nomre += 2
                else:
                    nomre -= 1
                

            print("azmoon tamam shod. baraye didan natije gozine 2 ra bezanid")

        case "2":
            if nomre > 20:
                print("vaziat: ghabool")
            elif 20 >= nomre >= 15:
                print("vaziat: niyaz be barresi")
            else:
                print("vaziat: radd")

        case "3":
            print("azmon mojajad shoroo shod. nomre shoma be 0 tabdil shod")
            print()
            nomre = 0
            for i in range(1, 16):

                q1 = int(input("1_ khoroji print(2 + 3) chist? 1.23  2.5  3.2+3  4.khata: "))
                print()
                if q1 == 2:
                    nomre += 2
                else:
                    nomre -= 1

                q2 = int(input(
                    "2_ kodam baraye gereftan vorudi ast? 1.print  2.input  3.len  4.range: "))
                print()
                if q2 == 2:
                    nomre += 2
                else:
                    nomre -= 1

                q3 = int(
                    input("3_ 7 // 2 chand mishavad? 1. 3.5  2. 4   3. 3  4. 1: "))
                print()
                if q3 == 3:
                    nomre += 2
                else:
                    nomre -= 1

                q4 = int(
                    input("4_ 7 % 2 chand mishavad? 1. 3  2. 1  3. 0  4. 2: "))
                print()
                if q4 == 2:
                    nomre += 2
                else:
                    nomre -= 1

                q5 = int(input(
                    "5_ kodam baraye tekrar be tedad na moshakhas monaseb ast? 1.for  2.if  3.while  4.input: "))
                print()
                if q5 == 3:
                    nomre += 2
                else:
                    nomre -= 1

                q6 = int(input(
                    "6_ kodam baraye tekrar be tedad moshakhas monaseb ast? 1.for  2.if  3.match  4.input: "))
                print()
                if q6 == 1:
                    nomre += 2
                else:
                    nomre -= 1

                q7 = int(input(
                    "7_ khoroji print('ab' * 3) chist? 1.ababab  2.ab3  3.khata  4.aaabbb: "))
                print()
                if q7 == 1:
                    nomre += 2
                else:
                    nomre -= 1

                q8 = int(input(
                    "8_ kodam reshte ra be adad sahih tabdil mikonad? 1.str  2.float  3.int  4.bool: "))
                print()
                if q8 == 3:
                    nomre += 2
                else:
                    nomre -= 1

                q9 = int(input(
                    "9_ range(3) che adadi tolid mikonad? 1.(1 2 3)  2.(0 1 2)  3.(0 1 2 3)  4.(3): "))
                print()
                if q9 == 2:
                    nomre += 2
                else:
                    nomre -= 1

                q10 = int(
                    input("10_ kodam alamat moghayese barabari ast? 1.=  2.==  3.=>  4.!=: "))
                print()
                if q10 == 2:
                    nomre += 2
                else:
                    nomre -= 1

                q11 = int(input(
                    "11_ baraye khoroj az halghe while az chi estefade mishavad? 1.stop  2.exit  3.break  4.end: "))
                print()
                if q11 == 3:
                    nomre += 2
                else:
                    nomre -= 1

                q12 = int(
                    input("12_ 2 ** 3 chand mishavad? 1.6ta  2.5ta  3.8ta  4.9ta: "))
                print()
                if q12 == 3:
                    nomre += 2
                else:
                    nomre -= 1

                q13 = int(input(
                    "13_ kodam nam motaghayer motabar ast? 1.2nom  2.nom_2  3.my-nom  4.for: "))
                print()
                if q13 == 2:
                    nomre += 2
                else:
                    nomre -= 1

                q14 = int(input(
                    "14_ natije 10 > 5 and 3 > 4 chist? 1.true  2.false 3.khata 4.na malom: "))
                print()
                if q14 == 2:
                    nomre += 2
                else:
                    nomre -= 1

                q15 = int(input(
                    "15_ case _ dar match case chekar mikonad? 1.baghie halat ha ra pooshesh midahad  2.halghe ra tamam mikonad  3.khata midahad  4.motaghayer misazad: "))
                print()
                if q15 == 2:
                    nomre += 2
                else:
                    nomre -= 1

        case _:
            break
