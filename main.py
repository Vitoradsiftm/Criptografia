# Importa a função de criptografia
from cipher import encrypt_file

# Importa a função de descriptografia
from decipher import decrypt_file


# Exibe menu para o usuário
print("1 - Criptografar")
print("2 - Descriptografar")

# Recebe a opção digitada
op = input("Escolha: ")

# Recebe o nome do arquivo
file = input("Arquivo de entrada: ")

# Recebe a chave
key = input("Digite a chave: ")


# ================================
# OPÇÃO 1 - CRIPTOGRAFAR
# ================================
if op == "1":
    try:
        encrypt_file(file, "arquivo_cifrado.bin", key)
        print("Arquivo criptografado com sucesso!")

    except FileNotFoundError:
        print("Erro: arquivo não encontrado.")


# ================================
# OPÇÃO 2 - DESCRIPTOGRAFAR
# ================================
elif op == "2":
    try:
        decrypt_file(file, "arquivo_recuperado", key)
        print("Arquivo recuperado com sucesso!")

    except FileNotFoundError:
        print("Erro: arquivo não encontrado.")

else:
    print("Opção inválida.")