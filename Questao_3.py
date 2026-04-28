import math

def calcular_raizes(a, b, c):
    if a == 0:
        print("O coeficiente 'a' não pode ser zero (não é equação do 2º grau).")
        return

    delta = b ** 2 - 4 * a * c
    print(f"\nDiscriminante (Δ) = {delta}")

    if delta > 0:
        x1 = (-b + math.sqrt(delta)) / (2 * a)
        x2 = (-b - math.sqrt(delta)) / (2 * a)
        print("A equação possui DUAS raízes reais distintas:")
        print(f"  x1 = {x1:.4f}")
        print(f"  x2 = {x2:.4f}")
    elif delta == 0:
        x = -b / (2 * a)
        print("A equação possui UMA raiz real (raízes iguais):")
        print(f"  x1 = x2 = {x:.4f}")
    else:
        print("A equação NÃO possui raízes reais (duas raízes complexas).")
        parte_real = -b / (2 * a)
        parte_imaginaria = math.sqrt(abs(delta)) / (2 * a)
        print(f"  z1 = {parte_real:.4f} + {parte_imaginaria:.4f}i")
        print(f"  z2 = {parte_real:.4f} - {parte_imaginaria:.4f}i")

print("=== Calculadora de Equação do 2º Grau ===")
print("Formato: ax² + bx + c = 0\n")

try:
    a = float(input("Digite o coeficiente a: "))
    b = float(input("Digite o coeficiente b: "))
    c = float(input("Digite o coeficiente c: "))
    calcular_raizes(a, b, c)
except ValueError:
    print("Erro: por favor, insira apenas valores numéricos.")