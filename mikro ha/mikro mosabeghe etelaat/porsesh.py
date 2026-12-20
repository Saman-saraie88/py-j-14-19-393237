





def porsesh_soalha(soalha, javabha, emtiazha, shomare):
    """10 soal ra miporsad va emtiaz ra dar list sabt mikonad

    Args:
        soalha (list): list matne soalha
        javabha (list): list javabe dorost har soal
        emtiazha (list): list emtiaz (joghrafi, tarikh)
        shomare (int): shomare khane emtiaz dar emtiazha (0 ya 1)
    """
    emtiazha[shomare] = 0
    for i in range(10):
        while True:
            javab = input(soalha[i])
            if javab == "1" or javab == "2" or javab == "3" or javab == "4":
                break
            print("faghat 1 ta 4 vared konid")

        if javab == javabha[i]:
            emtiazha[shomare] += 10
            print(f"doroste, emtiaz: {emtiazha[shomare]}")
        else:
            emtiazha[shomare] -= 10
            print(f"eshtebahe, emtiaz: {emtiazha[shomare]}")

    print(f"emtiaz in majmoe: {emtiazha[shomare]}")