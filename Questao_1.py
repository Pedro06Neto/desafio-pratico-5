import random

def jogo_adivinhacao():
    numero_secreto = random.randint(1, 100)
    palpites = []
    acertou = False

    print("=== Jogo de Adivinhação ===")
    print("Tente adivinhar o número entre 1 e 100!\n")

    while not acertou:
        try:
            palpite = int(input("Digite seu palpite: "))
        except ValueError:
            print("Por favor, digite um número inteiro válido.\n")
            continue

        palpites.append(palpite)

        if palpite < numero_secreto:
            print(f"Errou! O número secreto é MAIOR do que {palpite}.\n")
        elif palpite > numero_secreto:
            print(f"Errou! O número secreto é MENOR do que {palpite}.\n")
        else:
            acertou = True
            print("\n🎉 Parabéns! Você acertou!")
            print(f"O número secreto era: {numero_secreto}")
            print(f"Seus palpites foram: {palpites}")
            print(f"Quantidade de tentativas: {len(palpites)}")

jogo_adivinhacao()