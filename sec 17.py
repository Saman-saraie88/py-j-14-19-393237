

emtiaz1 = 0
emtiaz2 = 0


while True:
    entekhab = input(
        "1.shorooe mosabeghe \n2.moshahede emtiaz \n3.namayesh rotbe \n4.khorooj \nentekhab konid: ")
    match entekhab:
        case "1":
            while True:
                noe_soal = input(
                    "1.joghrafy \n2.tarikh \n3.khoroj \nentekhab konid: ")
                match noe_soal:
                    case  "1":

                        for i in range(1, 11):
                            print("faghat gozine haye 1 ta 4 ra vared konid\n")
                            q1 = int(
                                input("payetakhte iran ro bego? 1.tehran 2.mashhad 3.esfahan 4.tabriz: "))
                            if q1 == 1:
                                emtiaz1 += 10
                                print("doroste\n10 emtiaz gerefty: ", emtiaz1)
                            else:
                                emtiaz1 -= 10
                                print("eshtebahe\n10 emtiaz kasr shod: ", emtiaz1)

                            q2 = int(
                                input("iran dar kodam ghare hast? 1.oropa 2.afrigha 3.asia 4.amrica: "))
                            if q2 == 3:
                                emtiaz1 += 10
                                print("doroste\n10 emtiaz gerefty: ", emtiaz1)
                            else:
                                emtiaz1 -= 10
                                print("eshtebahe\n10 emtiaz kasr shod: ", emtiaz1)

                            q3 = int(
                                input("bozorgtarin keshvar jahan kodam ast? 1.iran 2.chin 3.russie 4.hend: "))
                            if q3 == 3:
                                emtiaz1 += 10
                                print("doroste\n10 emtiaz gerefty: ", emtiaz1)
                            else:
                                emtiaz1 -= 10
                                print("eshtebahe\n10 emtiaz kasr shod: ", emtiaz1)

                            q4 = int(
                                input("italya dar kodam ghare ast? 1.oropa 2.asia 3.afrigha 4.amrica: "))
                            if q4 == 1:
                                emtiaz1 += 10
                                print("doroste\n10 emtiaz gerefty: ", emtiaz1)
                            else:
                                emtiaz1 -= 10
                                print("eshtebahe\n10 emtiaz kasr shod: ", emtiaz1)

                            q5 = int(input(
                                "bozorgtarin darya jahan kodam ast? 1.caspian 2.amerika 3.meditarane 4.chin: "))
                            if q5 == 1:
                                emtiaz1 += 10
                                print("doroste\n10 emtiaz gerefty: ", emtiaz1)
                            else:
                                emtiaz1 -= 10
                                print("eshtebahe\n10 emtiaz kasr shod: ", emtiaz1)

                            q6 = int(
                                input("espania dar kodam ghare ast? 1.afrigha 2.asia 3.oropa 4.amrica: "))
                            if q6 == 3:
                                emtiaz1 += 10
                                print("doroste\n10 emtiaz gerefty: ", emtiaz1)
                            else:
                                emtiaz1 -= 10
                                print("eshtebahe\n10 emtiaz kasr shod: ", emtiaz1)

                            q7 = int(
                                input("borje piza dar kodam keshvar ast? 1.chin 2.espania 3.iran 4.italya: "))
                            if q7 == 4:
                                emtiaz1 += 10
                                print("doroste\n10 emtiaz gerefty: ", emtiaz1)
                            else:
                                emtiaz1 -= 10
                                print("eshtebahe\n10 emtiaz kasr shod: ", emtiaz1)

                            q8 = int(
                                input("por jamiatarin keshvar jahan kodam ast? 1.iran 2.chin 3.russie 4.hend: "))
                            if q8 == 2:
                                emtiaz1 += 10
                                print("doroste\n10 emtiaz gerefty: ", emtiaz1)
                            else:
                                emtiaz1 -= 10
                                print("eshtebahe\n10 emtiaz kasr shod: ", emtiaz1)

                            q9 = int(input(
                                "berezil dar kodam ghare ast? 1.oropa 2.amricaye shomali 3.afrigha 4.amricaye jonobi: "))
                            if q9 == 4:
                                emtiaz1 += 10
                                print("doroste\n10 emtiaz gerefty: ", emtiaz1)
                            else:
                                emtiaz1 -= 10
                                print("eshtebahe\n10 emtiaz kasr shod: ", emtiaz1)

                            q10 = int(input(
                                "kanada dar kodam ghare ast? 1.oropa 2.amricaye shomali 3.afrigha 4.amricaye jonobi: "))
                            if q10 == 2:
                                emtiaz1 += 10
                                print("doroste\n10 emtiaz gerefty: ", emtiaz1)
                            else:
                                emtiaz1 -= 10
                                print(
                                    "eshtebahe\n10 emtiaz kasr shod\nemtiaz in majmoe: ", emtiaz1)
                            break

                    case "2":

                        for i in range(1, 11):
                            print("faghat gozine haye 1 ta 4 ra vared konid\n")
                            q1 = int(input(
                                "ba ghedmat tarin keshvar jahan kodam ast? 1.iran 2.chin 3.russie 4.hend: "))
                            if q1 == 1:
                                emtiaz2 += 10
                                print("doroste\n10 emtiaz gerefty: ", emtiaz2)
                            else:
                                emtiaz2 -= 10
                                print("eshtebahe\n10 emtiaz kasr shod: ", emtiaz2)

                            q2 = int(input(
                                "bozorgtarin jang jahani kodam ast? 1.jang jahani aval 2.jang jahani dovom 3.jang iran va aragh 4.jang iran va amrica: "))
                            if q2 == 2:
                                emtiaz2 += 10
                                print("doroste\n10 emtiaz gerefty: ", emtiaz2)
                            else:
                                emtiaz2 -= 10
                                print("eshtebahe\n10 emtiaz kasr shod: ", emtiaz2)

                            q3 = int(input(
                                "korosh bozorg padeshahe kodam keshvar bod? 1.iran 2.chin 3.russie 4.hend: "))
                            if q3 == 1:
                                emtiaz2 += 10
                                print("doroste\n10 emtiaz gerefty: ", emtiaz2)
                            else:
                                emtiaz2 -= 10
                                print("eshtebahe\n10 emtiaz kasr shod: ", emtiaz2)

                            q4 = int(
                                input("hokomat pahlavi chand shah dasht? 1.3shah 2.4shah 3.2shah 4.6shah: "))
                            if q4 == 3:
                                emtiaz2 += 10
                                print("doroste\n10 emtiaz gerefty: ", emtiaz2)
                            else:
                                emtiaz2 -= 10
                                print("eshtebahe\n10 emtiaz kasr shod: ", emtiaz2)

                            q5 = int(input(
                                "naft iran dar kodam sal meli shod? 1.sal 1322 2.sal 1350 3.sal 1344 4.sal 1329: "))
                            if q5 == 4:
                                emtiaz2 += 10
                                print("doroste\n10 emtiaz gerefty: ", emtiaz2)
                            else:
                                emtiaz2 -= 10
                                print("eshtebahe\n10 emtiaz kasr shod: ", emtiaz2)

                            q6 = int(input(
                                "kodam keshvar az 10 keshvar e jahani est? 1.iran 2.chin 3.amrika 4.russie: "))
                            if q6 == 3:
                                emtiaz2 += 10
                                print("doroste\n10 emtiaz gerefty: ", emtiaz2)
                            else:
                                emtiaz2 -= 10
                                print("eshtebahe\n10 emtiaz kasr shod: ", emtiaz2)

                            q7 = int(
                                input("aramgah sadi dar koja ast? 1.tehran 2.shiraz 3.mashhad 4.esfahan: "))
                            if q7 == 2:
                                emtiaz2 += 10
                                print("doroste\n10 emtiaz gerefty: ", emtiaz2)
                            else:
                                emtiaz2 -= 10
                                print("eshtebahe\n10 emtiaz kasr shod: ", emtiaz2)

                            q8 = int(input(
                                "khamenei dar che sali mord? 1.sal 1360 2.sal 1404 3.sal 1390 4.sal 1400: "))
                            if q8 == 2:
                                emtiaz2 += 10
                                print("doroste\n10 emtiaz gerefty: ", emtiaz2)
                            else:
                                emtiaz2 -= 10
                                print("eshtebahe\n10 emtiaz kasr shod: ", emtiaz2)

                            q9 = int(input(
                                "korona dar che sali shoro shod? 1.sal 1398 2.sal 1399 3.sal 1400 4.sal 1401: "))
                            if q9 == 1:
                                emtiaz2 += 10
                                print("doroste\n10 emtiaz gerefty: ", emtiaz2)
                            else:
                                emtiaz2 -= 10
                                print("eshtebahe\n10 emtiaz kasr shod: ", emtiaz2)

                            q10 = int(input(
                                "korona dar che sali payan yaft? 1.sal 1400 2.sal 1399 3.sal 1402 4.sal 1401: "))
                            if q10 == 3:
                                emtiaz2 += 10
                                print("doroste\n10 emtiaz gerefty: ", emtiaz2)
                            else:
                                emtiaz2 -= 10
                                print(
                                    "eshtebahe\n10 emtiaz kasr shod\nemtiaz in majmoe: ", emtiaz2)
                            break
                    case "3":
                        break

        case "2":
            while True:
                mohasebe_emtiaz = input(
                    "1.moshahede emtiazat aval \n2.moshahede emtiazat dovom \n3.jam emtiaz \n4.khoroj \nentekhab konid: ")
                match mohasebe_emtiaz:
                    case "1":
                        print("emtiaz marbot joghrafi: ", emtiaz1)
                    case "2":
                        print("emtiaz marbot tarikh: ", emtiaz2)
                    case "3":
                        emtiaz = emtiaz1 + emtiaz2
                        print("emtiaz kol shoma: ", emtiaz)
                    case _:
                        break

        case "3":
            emtiaz = emtiaz1 + emtiaz2
            if emtiaz >= 180:
                print("rotbe shoma: 1")
            elif 180 > emtiaz >= 160:
                print("rotbe shoma: 2")
            elif 160 > emtiaz >= 140:
                print("rotbe shoma: 3")
            elif 140 > emtiaz >= 120:
                print("rotbe shoma: 4")
            elif 120 > emtiaz >= 100:
                print("rotbe shoma: 5")
            elif 100 > emtiaz >= 80:
                print("rotbe shoma: 6")
            elif 80 > emtiaz >= 60:
                print("rotbe shoma: 7")
            elif 60 > emtiaz >= 40:
                print("rotbe shoma: 8")
            elif 40 > emtiaz >= 20:
                print("rotbe shoma: 9")
            elif emtiaz < 20:
                print("rotbe shoma: 10")

        case "4":
            break
