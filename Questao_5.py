# ============================================================
# MÓDULO DE SENHAS (definido aqui no mesmo arquivo)
# ============================================================
import re

def verificar_senha(senha):
    erros = []

    # Critério 1: pelo menos 8 caracteres
    if len(senha) < 8:
        erros.append("❌ A senha deve ter pelo menos 8 caracteres.")

    # Critério 2: pelo menos uma letra maiúscula
    if not re.search(r'[A-Z]', senha):
        erros.append("❌ A senha deve conter pelo menos uma letra maiúscula.")

    # Critério 3: pelo menos um número
    if not re.search(r'[0-9]', senha):
        erros.append("❌ A senha deve conter pelo menos um número.")

    if erros:
        return False, erros
    else:
        return True, ["✅ Senha válida! Atende a todos os critérios da empresa."]


# ============================================================
# CÓDIGO PRINCIPAL
# ============================================================
print("=== Sistema de Verificação de Senhas — Cyber Segurança ===")
print("Critérios da empresa:")
print("  - Mínimo de 8 caracteres")
print("  - Pelo menos uma letra maiúscula")
print("  - Pelo menos um número\n")

senha = input("Digite a senha para verificar: ")

valida, mensagens = verificar_senha(senha)

print()
for msg in mensagens:
    print(msg)

if valida:
    print("Acesso permitido.")
else:
    print("\nSenha rejeitada. Por favor, corrija os problemas acima e tente novamente.")