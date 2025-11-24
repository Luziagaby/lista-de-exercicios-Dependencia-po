def determinar_vencedor():
    time1 = input("Digite o nome do primeiro time: ")
    gols_time1 = int(input("Digite o número de gols marcados pelo primeiro time: "))
    time2 = input("Digite o nome do segundo time: ")
    gols_time2 = int(input("Digite o número de gols marcados pelo segundo time: "))
    if gols_time1 > gols_time2:
        print("O vencedor é:", time1)
    elif gols_time2 > gols_time1:
        print("O vencedor é:", time2)
    else:
        print("Empate!")
