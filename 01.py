
def calcular_troco():
    preco_total = float(input("Digite o preço total da compra: "))
    valor_pagamento = float(input("Digite o valor pago pelo cliente: "))
    troco = valor_pagamento - preco_total
    print("Troco:", troco)