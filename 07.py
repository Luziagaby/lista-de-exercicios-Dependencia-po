def verificar_numero():
    num = float(input("Digite um número: "))
    if num > 0:
        print("O número é maior que zero.")
    elif num == 0:
        print("O número é igual a zero.")
    else:
        print("O número é menor que zero.")