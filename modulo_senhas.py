import re

def verificar_senha(senha):
    erros = []

    if len(senha) < 8:
        erros.append("❌ A senha deve ter pelo menos 8 caracteres.")

    if not re.search(r'[A-Z]', senha):
        erros.append("❌ A senha deve conter pelo menos uma letra maiúscula.")

    if not re.search(r'[0-9]', senha):
        erros.append("❌ A senha deve conter pelo menos um número.")

    if erros:
        return False, erros
    else:
        return True, ["✅ Senha válida! Atende a todos os critérios da empresa."]
