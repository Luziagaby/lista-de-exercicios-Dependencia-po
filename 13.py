def simular_eleicao():
    votos_candidato1 = 0
    votos_candidato2 = 0

    print("Eleição para presidente (2 candidatos)")
    for i in range(15):
        voto = int(input("Digite o número do candidato (1 ou 2): "))
        if voto == 1:
            votos_candidato1 += 1
        elif voto == 2:
            votos_candidato2 += 1
        else:
            print("Voto inválido.")

    print("Resultado da eleição:")
    print("Candidato 1:", votos_candidato1, "votos")
    print("Candidato 2:", votos_candidato2, "votos")

    if votos_candidato1 > votos_candidato2:
        print("O candidato 1 ganhou a eleição!")
    elif votos_candidato2 > votos_candidato1:
        print("O candidato 2 ganhou a eleição!")
    else:
        print("Empate!")