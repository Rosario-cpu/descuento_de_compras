# Función que va a calcular el descuento en base al monto total y porcentaje:

def calcular_descuento(monto_total, porcentaje_descuento):
    descuento = monto_total * (porcentaje_descuento / 100)
    return monto_total - descuento

# Este es el mensaje que va a poner en la "factura"

def main():
    print("FACTURA DE COMPRAS")
    print("=" * 30)
    print("{:<10} {:<10} {:<10}".format("Compra", "Desc.", "Total"))
    print("-" * 30)

    # Compra 1 - utilizar el descuento por defecto del (10%)
    monto1 = 100
    total1 = calcular_descuento(monto1, 10)
    print("{:<10} {:<10} {:<10}".format(monto1, monto1 - total1, total1))

    # Compra 2 - utilizar el descuento personalizado del (20%)
    monto2 = 200
    porcentaje2 = 20
    total2 = calcular_descuento(monto2, porcentaje2)
    print("{:<10} {:<10} {:<10}".format(monto2, monto2 - total2, total2))

# Ejecutar el programa
main()
