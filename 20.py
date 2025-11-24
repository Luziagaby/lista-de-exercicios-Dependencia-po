def calcular_media_notas():
    notas = []
    for i in range(4):
        nota = float(input("Digite a nota: "))
        notas.append(nota)
    media = sum(notas) / 4
    print("Notas:", notas)
    print("Média:", media)