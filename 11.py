def exibir_pares():
    print("Digite 10 números:")
    for i in range(10):
        num = int(input())
        if num % 2 == 0:
            print(num)