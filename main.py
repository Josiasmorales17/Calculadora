import itertools

# ---------------- FUNCIONES ----------------

def operaciones_matematicas():
    print("\n--- OPERACIONES MATEMÁTICAS ---")
    a = float(input("Ingrese el primer número: "))
    b = float(input("Ingrese el segundo número: "))

    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicación")
    print("4. División")
    print("5. Potencia")

    opcion = int(input("Seleccione una operación: "))

    if opcion == 1:
        print("Resultado:", a + b)
    elif opcion == 2:
        print("Resultado:", a - b)
    elif opcion == 3:
        print("Resultado:", a * b)
    elif opcion == 4:
        if b != 0:
            print("Resultado:", a / b)
        else:
            print("Error: división por cero")
    elif opcion == 5:
        print("Resultado:", a ** b)
    else:
        print("Opción inválida")


def operaciones_conjuntos():
    print("\n--- OPERACIONES CON CONJUNTOS ---")

    A = set(map(int, input("Ingrese A (ej: 1,2,3): ").split(",")))
    B = set(map(int, input("Ingrese B (ej: 3,4,5): ").split(",")))

    print("A =", A)
    print("B =", B)

    print("1. Unión")
    print("2. Intersección")
    print("3. Diferencia (A - B)")
    print("4. Diferencia simétrica")
    print("5. Producto cartesiano")
    print("6. Cardinalidad")

    opcion = int(input("Seleccione una opción: "))

    if opcion == 1:
        print("Unión:", A | B)
    elif opcion == 2:
        print("Intersección:", A & B)
    elif opcion == 3:
        print("Diferencia:", A - B)
    elif opcion == 4:
        print("Diferencia simétrica:", A ^ B)
    elif opcion == 5:
        producto = {(a, b) for a in A for b in B}
        print("Producto cartesiano:", producto)
    elif opcion == 6:
        print("Cardinalidad A:", len(A))
        print("Cardinalidad B:", len(B))
    else:
        print("Opción inválida")


def operaciones_logicas():
    print("\n--- OPERACIONES LÓGICAS ---")

    p = input("Ingrese p (True/False): ") == "True"
    q = input("Ingrese q (True/False): ") == "True"

    print("1. Conjunción (AND)")
    print("2. Disyunción (OR)")
    print("3. Negación (NOT p)")
    print("4. Condicional (p -> q)")
    print("5. Bicondicional")

    opcion = int(input("Seleccione una opción: "))

    if opcion == 1:
        print("Resultado:", p and q)
    elif opcion == 2:
        print("Resultado:", p or q)
    elif opcion == 3:
        print("Resultado:", not p)
    elif opcion == 4:
        print("Resultado:", (not p) or q)
    elif opcion == 5:
        print("Resultado:", p == q)
    else:
        print("Opción inválida")


def clasificacion_logica():
    print("\n--- CLASIFICACIÓN LÓGICA ---")
    print("Expresión: (p AND q) -> p\n")

    resultados = []

    for p, q in itertools.product([True, False], repeat=2):
        expresion = (not (p and q)) or p
        resultados.append(expresion)
        print("p =", p, "q =", q, "->", expresion)

    if all(resultados):
        print("\nEs una TAUTOLOGÍA")
    elif not any(resultados):
        print("\nEs una CONTRADICCIÓN")
    else:
        print("\nEs una CONTINGENCIA")


# ---------------- PROGRAMA PRINCIPAL ----------------

while True:
    print("\n====== CALCULADORA LÓGICA Y MATEMÁTICA ======")
    print("1. Operaciones matemáticas")
    print("2. Operaciones con conjuntos")
    print("3. Operaciones lógicas")
    print("4. Clasificación lógica")
    print("5. Salir")

    opcion = int(input("Seleccione una opción: "))

    if opcion == 1:
        operaciones_matematicas()
    elif opcion == 2:
        operaciones_conjuntos()
    elif opcion == 3:
        operaciones_logicas()
    elif opcion == 4:
        clasificacion_logica()
    elif opcion == 5:
        print("Saliendo del programa...")
        break
    else:
        print("Opción inválida")
        