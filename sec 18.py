

emtiaz = 0


while True:
    azmon = input(
        "1.shoroe azmon \n2.namayesh natije \n3.khoroj \nentekhab konid: ")
    match azmon:
        case "1":
            while True:
                shoroe = input("1.shoroe azmon 2.bazgasht be menu: ")
                match shoroe:
                    case "1":

                        for i in range(1, 11):
                            print("faghat gozine haye 1 ta 4 ra vared konid\n")
                            q1 = int(input(
                                "1_cheragh ghermez be che mani ast? 1.ist 2.tavaqof 3.sorat bishtar 4.pichidan: ")),print()
                            if q1 == 2:
                                emtiaz += 2

                            q2 = int(input(
                                "2_bastane kamarbande eyemni baraye che kasi lazeme? 1.ranande 2.sar nesheine jolo 3.ranande va sar nesheinan 4.bacheha: ")),print()
                            if q2 == 3:
                                emtiaz += 2

                            q3 = int(input(
                                "3_vaghti cheraghe rahnamaye zard mishe, chekar bayad kard? 1.sorat ro ziad kon 2.age emkan dare motevaghef sho 3.be sorat edame bede 4.bogh bezan: ")),print()
                            if q3 == 2:
                                emtiaz += 2

                            q4 = int(input(
                                "4_dar moghe ranandegi, estefade az mobile chetore? 1.mojaz 2.faghat dar shab mojaz 3.mamnoo 4.faghat dar bozorgrah mojaz: ")),print()
                            if q4 == 3:
                                emtiaz += 2

                            q5 = int(input(
                                "5_vaghti be khate aber pyade nazdik mishim, chekar bayad bokonim? 1.sorat ro ziad konim 2.age bood, ist konim 3.boogh bezanim 4.be sorat edame bedim: ")),print()
                            if q5 == 2:
                                emtiaz += 2

                            q6 = int(input(
                                "6_tabloe stop be che mani ast? 1.sorat ro ziad kon 2.ist kamel 3.faghat boogh bezan 4.be rast beran: ")),print()
                            if q6 == 2:
                                emtiaz += 2

                            q7 = int(input(
                                "7_vaghti baroon miad, fasele ba mashine jolo bayad chetor bashe?1.bishtar 2.mesle ghabl 3.kamtar 4.farghi nadare: ")),print()
                            if q7 == 1:
                                emtiaz += 2

                            q8 = int(input(
                                "8_vaghti dar bozorgrah hastim, che sorati mojaz ast? 1.80 2.100 3.140 4.120: ")),print()
                            if q8 == 4:
                                emtiaz += 2

                            q9 = int(input(
                                "9_sabghat gereftan az koja mamnooe?1.jade ye mostaghim 2.pich ba dide kam 3.bozorgrah 4.masir ba khate sefid: ")),print()
                            if q9 == 1:
                                emtiaz += 2

                            q10 = int(
                                input("10_vaghti dar shahr hastim, che sorati mojaz ast? 1.50 2.60 3.70 4.80: ")),print()
                            if q10 == 2:
                                emtiaz += 2
                            break

                    case "2":
                        break

        case "2":
            if emtiaz >= 14:
                print(f"shoma {emtiaz} emtiaz gereftid va ghabol shodid.")
            else:
                print(
                    f"shoma {emtiaz} emtiaz gereftid va ghabol nashodid.\nbishtar talash konid.")

        case "3":
            break
