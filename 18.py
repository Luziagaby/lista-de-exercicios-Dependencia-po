def converter_hora(hora, minuto):
    periodo = "A.M."
    if hora >= 12:
        periodo = "P.M."
        hora -= 12
    if hora == 0:
        hora = 12  # Meia-noite
    return f"{hora}:{minuto:02d} {periodo}"