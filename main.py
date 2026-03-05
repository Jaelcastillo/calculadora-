def exchange_money(budget, exchange_rate):
    """
    Convierte el dinero usando la tasa de cambio.
    """
    return budget / exchange_rate

if __name__ == "__main__":
    # Pedir al usuario los datos
    budget = float(input("Ingresa tu presupuesto: "))
    exchange_rate = float(input("Ingresa la tasa de cambio: "))

    # Calcular y mostrar resultado
    converted = exchange_money(budget, exchange_rate)
    print(f"El equivalente en moneda extranjera es: {converted}")