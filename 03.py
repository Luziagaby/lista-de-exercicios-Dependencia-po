def calcular_litros_gasolina():
    distancia = float(input("Digite a distância a ser percorrida (em km): "))
    km_por_litro = float(input("Digite quantos km o veículo faz por litro: "))
    litros = distancia / km_por_litro
    print("Quantidade de litros necessária:", litros)