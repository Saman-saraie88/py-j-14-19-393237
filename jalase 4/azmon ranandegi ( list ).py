






javabha = [2, 3, 2, 3, 2, 2, 1, 4, 2, 2]

emtiaz = 0

while True:
    azmon = input("1.shoroe azmon \n2.namayesh natije \n3.khoroj \nentekhab konid: ")
    match azmon:
        case "1":
            emtiaz = 0
            print("faghat gozine haye 1 ta 4 ra vared konid\n")
            savalat = [
                "1_cheragh ghermez be che mani ast? 1.harekat 2.tavaqof 3.sorat bishtar 4.pichidan: ",
                "2_bastane kamarbande eyemni baraye che kasi lazeme? 1.ranande 2.sar neshine jolo 3.ranande va sar neshinan 4.bacheha: ",
                "3_vaghti cheraghe rahnamaye zard mishe, chekar bayad kard? 1.sorat ro ziad kon 2.age emkan dare motevaghef sho 3.be sorat edame bede 4.bogh bezan: ",
                "4_dar moghe ranandegi, estefade az mobile chetore? 1.mojaz 2.faghat dar shab mojaz 3.mamnoo 4.faghat dar bozorgrah mojaz: ",
                "5_vaghti be khate aber piade nazdik mishim, chekar bayad bokonim? 1.sorat ro ziad konim 2.age aberi bood, ist konim 3.bogh bezanim 4.be sorat edame bedim: ",
                "6_tabloe stop be che mani ast? 1.sorat ro ziad kon 2.ist kamel 3.faghat bogh bezan 4.be rast boro: ",
                "7_vaghti baroon miad, fasele ba mashine jolo bayad chetor bashe? 1.bishtar 2.mesle ghabl 3.kamtar 4.farghi nadare: ",
                "8_dar bozorgrah, che sorati mojaz ast? 1.80 2.100 3.140 4.120: ",
                "9_sabghat gereftan koja mamnooe? 1.jade ye mostaghim 2.pich ba dide kam 3.bozorgrah 4.masir ba khate monghate: ",
                "10_vaghti dar shahr hastim, che sorati mojaz ast? 1.50 2.60 3.70 4.80: "]
            javabha = [2, 3, 2, 3, 2, 2, 1, 4, 2, 2]
            for i in range(len(savalat)):
                javab = int(input(savalat[i]))
                print()
                if javab == javabha[i]:
                    emtiaz += 2

        case "2":
            if emtiaz >= 14:
                print(f"shoma {emtiaz} emtiaz gereftid va ghabol shodid.")
            else:
                print(f"shoma {emtiaz} emtiaz gereftid va ghabol nashodid.\nbishtar talash konid.")

        case "3":
            break