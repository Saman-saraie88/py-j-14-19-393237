







emtiaz1 = 0
emtiaz2 = 0

while True:
    entekhab = input("1.shorooe mosabeghe \n2.moshahede emtiaz \n3.namayesh rotbe \n4.khorooj \nentekhab konid: ")
    match entekhab:
        case "1":
            while True:
                noe_soal = input("1.joghrafy \n2.tarikh \n3.khoroj \nentekhab konid: ")
                match noe_soal:
                    case "1":
                        emtiaz1 = 0
                        for i in range(1, 11):
                            match i:
                                case 1:
                                    matn_soal = "payetakhte iran ro bego? 1.tehran 2.mashhad 3.esfahan 4.tabriz: "
                                    javab_dorost = "1"
                                case 2:
                                    matn_soal = "iran dar kodam ghare hast? 1.oropa 2.afrigha 3.asia 4.amrica: "
                                    javab_dorost = "3"
                                case 3:
                                    matn_soal = "bozorgtarin keshvar jahan kodam ast? 1.iran 2.chin 3.russie 4.hend: "
                                    javab_dorost = "3"
                                case 4:
                                    matn_soal = "italya dar kodam ghare ast? 1.oropa 2.asia 3.afrigha 4.amrica: "
                                    javab_dorost = "1"
                                case 5:
                                    matn_soal = "bozorgtarin darya jahan kodam ast? 1.caspian 2.amerika 3.meditarane 4.chin: "
                                    javab_dorost = "1"
                                case 6:
                                    matn_soal = "espania dar kodam ghare ast? 1.afrigha 2.asia 3.oropa 4.amrica: "
                                    javab_dorost = "3"
                                case 7:
                                    matn_soal = "borje piza dar kodam keshvar ast? 1.chin 2.espania 3.iran 4.italya: "
                                    javab_dorost = "4"
                                case 8:
                                    matn_soal = "por jamiatarin keshvar jahan kodam ast? 1.iran 2.chin 3.russie 4.hend: "
                                    javab_dorost = "4"
                                case 9:
                                    matn_soal = "berezil dar kodam ghare ast? 1.oropa 2.amricaye shomali 3.afrigha 4.amricaye jonobi: "
                                    javab_dorost = "4"
                                case 10:
                                    matn_soal = "kanada dar kodam ghare ast? 1.oropa 2.amricaye shomali 3.afrigha 4.amricaye jonobi: "
                                    javab_dorost = "2"

                            while True:
                                javab = input(matn_soal)
                                if javab == "1" or javab == "2" or javab == "3" or javab == "4":
                                    break
                                print("faghat 1 ta 4 vared konid")

                            if javab == javab_dorost:
                                emtiaz1 += 10
                                print(f"doroste, emtiaz: {emtiaz1}")
                            else:
                                emtiaz1 -= 10
                                print(f"eshtebahe, emtiaz: {emtiaz1}")

                        print(f"emtiaz in majmoe: {emtiaz1}")

                    case "2":
                        emtiaz2 = 0
                        for i in range(1, 11):
                            match i:
                                case 1:
                                    matn_soal = "ba ghedmat tarin keshvar jahan kodam ast? 1.iran 2.chin 3.russie 4.hend: "
                                    javab_dorost = "1"
                                case 2:
                                    matn_soal = "bozorgtarin jang jahani kodam ast? 1.jang jahani aval 2.jang jahani dovom 3.jang iran va aragh 4.jang iran va amrica: "
                                    javab_dorost = "2"
                                case 3:        
                                    matnsoal = "korosh bozorg padeshahe kodam keshvar bod? 1.iran 2.chin 3.russie 4.hend: "
                                    javab_dorost = "1"
                                case 4:        
                                    matn_soal = "hokomat pahlavi chand shah dasht? 1.3shah 2.4shah 3.2shah 4.6shah: "
                                    javab_dorost = "3"
                                case 5:        
                                    matn_soal = "naft iran dar kodam sal meli shod? 1.sal 1322 2.sal 1350 3.sal 1344 4.sal 1329: "
                                    javab_dorost = "4"
                                case 6:        
                                    matn_soal = "kodam keshvar dar sal 2026 ba iran jang dasht? 1.iran 2.chin 3.amrika 4.russie: "
                                    javab_dorost = "3"
                                case 7:        
                                    matn_soal = "aramgah sadi dar koja ast? 1.tehran 2.shiraz 3.mashhad 4.esfahan: "
                                    javab_dorost = "2"
                                case 8:        
                                    matn_soal = "khamenei dar che sali mord? 1.sal 1360 2.sal 1404 3.sal 1390 4.sal 1400: "
                                    javab_dorost = "2"
                                case 9:        
                                    matn_soal = "korona dar che sali shoro shod? 1.sal 1398 2.sal 1399 3.sal 1400 4.sal 1401: "
                                    javab_dorost = "1"
                                case 10:        
                                    matn_soal = "korona dar che sali payan yaft? 1.sal 1400 2.sal 1399 3.sal 1402 4.sal 1401: "
                                    javab_dorost = "3"

                            while True:
                                javab = input(matn_soal)
                                if javab == "1" or javab == "2" or javab == "3" or javab == "4":
                                    break
                                print("faghat 1 ta 4 vared konid")

                            if javab == javab_dorost:
                                emtiaz2 += 10
                                print(f"doroste, emtiaz: {emtiaz2}")
                            else:
                                emtiaz2 -= 10
                                print(f"eshtebahe, emtiaz: {emtiaz2}")

                        print(f"emtiaz in majmoe: {emtiaz2}")

                    case _:
                        break

        case "2":
            while True:
                mohasebe_emtiaz = input("1.moshahede emtiazat aval \n2.moshahede emtiazat dovom \n3.jam emtiaz \n4.khoroj \nentekhab konid: ")
                match mohasebe_emtiaz:
                    case "1":
                        print(f"emtiaz marbot joghrafi: {emtiaz1}")
                    case "2":
                        print(f"emtiaz marbot tarikh: {emtiaz2}")
                    case "3":
                        emtiaz = emtiaz1 + emtiaz2
                        print(f"emtiaz kol shoma: {emtiaz}")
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
            else:
                print("rotbe shoma: 10")

        case _:
            break