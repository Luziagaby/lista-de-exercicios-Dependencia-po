def contar_consoantes():
    consoantes = "dfrvdjg"
    contador = 0
    lista_consoantes = []
    string = input("Digite 10 caracteres: ")
    for char in string:
        if char in consoantes:
            contador += 1
            lista_consoantes.append(char)
    print("Número de consoantes:", contador)
    print("Consoantes:", lista_consoantes)