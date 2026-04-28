import re

def extrair_telefones(texto):
    # Padrão: (XX) XXXXX-XXXX — DDD entre parênteses, 5 dígitos, hífen, 4 dígitos
    padrao = r'\(\d{2}\) \d{5}-\d{4}'
    telefones = re.findall(padrao, texto)

    if telefones:
        return telefones
    else:
        print("Nenhum número de telefone encontrado no formato (XX) XXXXX-XXXX.")
        return []

print("=== Extrator de Telefones ===")
texto = input("Digite um texto contendo número(s) de telefone:\n")

resultado = extrair_telefones(texto)

if resultado:
    print(f"\nTelefones encontrados: {resultado}")