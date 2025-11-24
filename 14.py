def calcular_total_compra():
    total_compra = 0
    print("Digite o preço de cada um dos 10 itens:")
    for i in range(10):
        preco_item = float(input())
        total_compra += preco_item

    print("Total a pagar:", total_compra)