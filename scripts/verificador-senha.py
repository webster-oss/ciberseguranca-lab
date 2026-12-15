"""Verificador local e educacional de força de senha.

A senha é lida sem eco no terminal, analisada apenas em memória e nunca
é salva ou enviada para qualquer lugar.

Uso:
    python verificador-senha.py
"""

import getpass
import string


def avaliar(senha: str) -> list[str]:
    observacoes = []

    if len(senha) < 12:
        observacoes.append("Use pelo menos 12 caracteres; frases longas são melhores.")
    if not any(c.islower() for c in senha):
        observacoes.append("Adicione letras minúsculas.")
    if not any(c.isupper() for c in senha):
        observacoes.append("Adicione letras maiúsculas.")
    if not any(c.isdigit() for c in senha):
        observacoes.append("Adicione números.")
    if not any(c in string.punctuation for c in senha):
        observacoes.append("Adicione símbolos, se o serviço permitir.")
    if len(set(senha)) <= 4:
        observacoes.append("Evite repetir poucos caracteres.")
    if senha.lower() in {"senha", "password", "123456", "qwerty"}:
        observacoes.append("Esta é uma senha comum e fácil de adivinhar.")

    return observacoes


if __name__ == "__main__":
    senha_digitada = getpass.getpass("Digite uma senha para avaliar (não será salva): ")
    resultado = avaliar(senha_digitada)

    if resultado:
        print("Pontos para melhorar:")
        for item in resultado:
            print(f"- {item}")
    else:
        print("Boa estrutura. Ainda assim, use uma senha única e ative MFA.")
