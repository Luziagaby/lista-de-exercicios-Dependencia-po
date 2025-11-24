def ler_e_mostrar_numeros():
    numeros = []
    for i in range(5):
        num = int(input("Digite um número inteiro: "))
        numeros.append(num)
    print("Números digitados:", numeros)