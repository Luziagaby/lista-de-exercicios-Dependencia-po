def calcular_total_conta():
    litros_abastecidos = float(input("Digite a quantidade de litros abastecidos: "))
    valor_por_litro = float(input("Digite o valor por litro: "))
    total = litros_abastecidos * valor_por_litro
    print("Valor total da conta:", total)