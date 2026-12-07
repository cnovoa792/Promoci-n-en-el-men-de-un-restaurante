"""
Fundamentos de Programación (213022) - Fase 5 Evaluación Final POA
Problema 2: Promoción en el menú de un restaurante

Matriz del menú: [Nombre del producto, Categoría, Precio base]
Regla: 15 % de descuento si el producto pertenece a la categoría objetivo
Y su precio base es mayor al umbral. En otro caso se mantiene el precio base.
"""

# ---------------------------------------------------------------
# Constantes y parámetros de la promoción
# ---------------------------------------------------------------
DESCUENTO = 0.15                       # 15 %
CATEGORIA_OBJETIVO = "Platos fuertes"  # categoría que recibe la promoción
UMBRAL_PRECIO = 20000                  # precio base mínimo (COP)

# ---------------------------------------------------------------
# Matriz del menú (8 productos, 4 categorías)
# [Nombre del producto, Categoría, Precio base]
# ---------------------------------------------------------------
menu = [
    ["Bandeja paisa",       "Platos fuertes", 32000],
    ["Sancocho de gallina", "Platos fuertes", 28000],
    ["Arroz con pollo",     "Platos fuertes", 18000],
    ["Ensalada mixta",      "Entradas",       12000],
    ["Empanadas x3",        "Entradas",        9000],
    ["Jugo natural",        "Bebidas",         7000],
    ["Limonada de coco",    "Bebidas",         9500],
    ["Cheesecake",          "Postres",        15000],
]


# ---------------------------------------------------------------
# Módulo: cálculo del precio final de un producto
# ---------------------------------------------------------------
def calcular_precio_final(producto, categoria_objetivo, umbral):
    """Recibe una fila de la matriz [nombre, categoría, precio_base] y
    devuelve el precio final aplicando la promoción cuando corresponde."""
    categoria = producto[1]
    precio_base = producto[2]

    if categoria == categoria_objetivo and precio_base > umbral:
        return precio_base * (1 - DESCUENTO)
    return precio_base


# ---------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------
def main():
    print("=" * 62)
    print("        MENÚ DEL RESTAURANTE - PROMOCIÓN APLICADA")
    print("=" * 62)
    print(f"Promoción: {int(DESCUENTO * 100)} % en '{CATEGORIA_OBJETIVO}' "
          f"con precio base > ${UMBRAL_PRECIO:,}")
    print("-" * 62)
    print(f"{'Producto':<22}{'Precio base':>14}{'Precio final':>16}")
    print("-" * 62)

    for producto in menu:
        nombre = producto[0]
        precio_base = producto[2]
        precio_final = calcular_precio_final(producto, CATEGORIA_OBJETIVO,
                                             UMBRAL_PRECIO)
        # Marca visual si el producto tiene promoción
        marca = "  <- promoción" if precio_final < precio_base else ""
        print(f"{nombre:<22}{'$' + format(precio_base, ',.0f'):>14}"
              f"{'$' + format(precio_final, ',.0f'):>16}{marca}")

    print("=" * 62)


if __name__ == "__main__":
    main()