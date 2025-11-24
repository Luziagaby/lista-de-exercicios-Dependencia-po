def calcular_faturamento():
    num_viagens = int(input("Digite o número de viagens realizadas no dia: "))
    faturamento_total = 0

    for i in range(num_viagens):
        valor_viagem = float(input("Digite o valor da viagem: "))
        faturamento_total += valor_viagem

    print("Faturamento diário do taxista:", faturamento_total)