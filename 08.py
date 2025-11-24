def classificar_imc():
    imc = float(input("Digite o valor do IMC: "))
    if imc > 25.0:
        print("Você está acima do peso!")
    elif 18.5 <= imc <= 24.9:
        print("Você está em seu peso normal!")
    else:
        print("Você está abaixo do peso!")
