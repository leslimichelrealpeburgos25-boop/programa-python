def calcular_precio_final(precio_base, categoria, categoria_objetivo, umbral_precio):
    if categoria.strip().lower() == categoria_objetivo.strip().lower() and precio_base > umbral_precio:
        return precio_base * 0.85
    return precio_base


def main():
    # [Nombre del producto, Categoría, Precio base]
    menu = [
        ["Hamburguesa Doble", "Platos Fuertes", 28000],
        ["Pizza Margarita", "Platos Fuertes", 22000],
        ["Jugo de Mora", "Bebidas", 7500],
        ["Limonada de Coco", "Bebidas", 11000],
        ["Cheesecake", "Postres", 14500],
        ["Ensalada César", "Entradas", 16000],
    ]

    categoria_objetivo = "Platos Fuertes"
    umbral_precio = 25000

    for producto, categoria, precio_base in menu:
        precio_final = calcular_precio_final(precio_base, categoria, categoria_objetivo, umbral_precio)
        print(f"Producto: {producto} | Precio base: ${precio_base} | Precio final: ${precio_final}")


if __name__ == "__main__":
    main()