def exibir_mes():
    meses = {
        1: "Janeiro", 2: "Fevereiro", 3: "Março", 4: "Abril",
        5: "Maio", 6: "Junho", 7: "Julho", 8: "Agosto",
        9: "Setembro", 10: "Outubro", 11: "Novembro", 12: "Dezembro"
    }
    numero_mes = int(input("Digite um número entre 1 e 12: "))
    if 1 <= numero_mes <= 12:
        print(meses[numero_mes])
    else:
        print("Número inválido. Digite um número entre 1 e 12.")