def encontrar_idade():
    pessoas = []
    for i in range(5):
        nome = input("Digite o nome da pessoa: ")
        idade = int(input("Digite a idade da pessoa: "))
        pessoas.append({"nome": nome, "idade": idade})

    mais_nova = pessoas[0]
    mais_velha = pessoas[0]
    soma_idades = 0

    for pessoa in pessoas:
        if pessoa["idade"] < mais_nova["idade"]:
            mais_nova = pessoa
        if pessoa["idade"] > mais_velha["idade"]:
            mais_velha = pessoa
        soma_idades += pessoa["idade"]

    media_idades = soma_idades / 5

    print("Pessoa mais nova:", mais_nova["nome"], mais_nova["idade"])
    print("Pessoa mais velha:", mais_velha["nome"], mais_velha["idade"])
    print("Média das idades:", media_idades)
