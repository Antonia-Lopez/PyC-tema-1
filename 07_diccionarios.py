""" Sesión 7 — Estructuras de datos II (A.1.2)

Diccionarios y conjuntos. Estructuras anidadas (lista de diccionarios).
Práctica: cada movimiento como diccionario {fecha, concepto, importe, categoria}; recuento por categoría.
Producto: 07_diccionarios.py. """

movimientos = [
    {"fecha": "28/11/2026", "concepto": "Compra", "importe": 30, "categoria": "Comida"},
    {"fecha": "28/11/2026", "concepto": "Gasolina", "importe": 50, "categoria": "Transporte"},
    {"fecha": "29/11/2026", "concepto": "Pan", "importe": 5, "categoria": "Comida"},
    {"fecha": "29/11/2026", "concepto": "Cine", "importe": 10, "categoria": "Ocio"}
]

categorias = set()

for movimiento in movimientos:
    categorias.add(movimiento["categoria"])

print("Categorias:", categorias)

recuento = {}

for movimiento in movimientos:
    categoria = movimiento["categoria"]

    if categoria in recuento:
        recuento[categoria] += 1
    else:
        recuento[categoria] = 1

print("Recuento por categoria:")

for categoria in recuento:
    print(categoria, ":", recuento[categoria])