import math

def area_triangulo():
    print("\n-- Triângulo --")
    b = float(input("Digite a base: "))
    h = float(input("Digite a altura: "))
    area = (b * h) / 2
    print(f"Área do Triângulo: {area:.2f}")

def area_retangulo():
    print("\n-- Retângulo --")
    b = float(input("Digite a base: "))
    h = float(input("Digite a altura: "))
    area = b * h
    print(f"Área do Retângulo: {area:.2f}")

def area_quadrado():
    print("\n-- Quadrado --")
    l = float(input("Digite o lado: "))
    area = l ** 2
    print(f"Área do Quadrado: {area:.2f}")

def area_trapezio():
    print("\n-- Trapézio --")
    B = float(input("Digite a base maior (B): "))
    b = float(input("Digite a base menor (b): "))
    h = float(input("Digite a altura: "))
    area = ((B + b) * h) / 2
    print(f"Área do Trapézio: {area:.2f}")

def area_losango():
    print("\n-- Losango --")
    D = float(input("Digite a diagonal maior (D): "))
    d = float(input("Digite a diagonal menor (d): "))
    area = (D * d) / 2
    print(f"Área do Losango: {area:.2f}")

def area_circulo():
    print("\n-- Círculo --")
    r = float(input("Digite o raio: "))
    area = math.pi * r ** 2
    print(f"Área do Círculo: {area:.2f}")

def menu():
    print("\n=== Calculadora de Áreas de Figuras Planas ===")
    print("1 - Triângulo")
    print("2 - Retângulo")
    print("3 - Quadrado")
    print("4 - Trapézio")
    print("5 - Losango")
    print("6 - Círculo")
    print("0 - Sair")

while True:
    menu()
    opcao = input("\nEscolha uma figura: ")

    if opcao == "1":
        area_triangulo()
    elif opcao == "2":
        area_retangulo()
    elif opcao == "3":
        area_quadrado()
    elif opcao == "4":
        area_trapezio()
    elif opcao == "5":
        area_losango()
    elif opcao == "6":
        area_circulo()
    elif opcao == "0":
        print("Encerrando o programa. Até logo!")
        break
    else:
        print("Opção inválida! Tente novamente.")