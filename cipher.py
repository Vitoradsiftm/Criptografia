# Importa a função de padding PKCS#7 e o tamanho do bloco (16 bytes)
from padding import pkcs7_pad, BLOCK_SIZE


# ================================
# FUNÇÃO PARA GERAR A CHAVE
# ================================
def generate_key(user_key):
    # Converte a chave digitada pelo usuário (string) para bytes
    key = user_key.encode()

    # Se a chave tiver mais de 16 bytes:
    # corta para ficar exatamente com 16 bytes
    if len(key) > 16:
        return key[:16]

    # Se a chave tiver menos de 16 bytes:
    # completa com zeros à direita até atingir 16 bytes
    return key.ljust(16, b'\0')


# ================================
# OPERAÇÃO XOR ENTRE BLOCO E CHAVE
# ================================
def xor_block(block, key):
    # Para cada byte do bloco:
    # faz XOR com o byte correspondente da chave
    return bytes([b ^ k for b, k in zip(block, key)])


# ================================
# SUBSTITUIÇÃO DE BYTES
# ================================
def substitute(block):
    # Para cada byte do bloco:
    # soma 17 e aplica módulo 256
    # Isso simula uma etapa de substituição (como o S-Box do AES)
    return bytes([(b + 17) % 256 for b in block])


# ================================
# PERMUTAÇÃO DE BYTES
# ================================
def permute(block):
    # Inverte a ordem dos bytes do bloco
    # Isso simula uma etapa de embaralhamento
    return block[::-1]


# ================================
# CIFRAGEM DE UM BLOCO (16 bytes)
# ================================
def encrypt_block(block, key):
    # Etapa 1: XOR com a chave
    block = xor_block(block, key)

    # Etapa 2: Substituição
    block = substitute(block)

    # Etapa 3: Permutação
    block = permute(block)

    # Etapa 4: Novo XOR com a chave
    block = xor_block(block, key)

    # Retorna o bloco cifrado
    return block


# ================================
# CIFRAGEM DO ARQUIVO
# ================================
def encrypt_file(input_file, output_file, key):

    # Gera a chave de 16 bytes
    key = generate_key(key)

    # Abre o arquivo de entrada em modo binário
    with open(input_file, 'rb') as f:
        data = f.read()

    # Aplica o padding PKCS#7
    # Garante que o tamanho seja múltiplo de 16 bytes
    data = pkcs7_pad(data)

    # Inicializa variável para armazenar os dados criptografados
    encrypted = b''

    # Percorre os dados de 16 em 16 bytes (tamanho do bloco)
    for i in range(0, len(data), BLOCK_SIZE):

        # Extrai um bloco de 16 bytes
        block = data[i:i+BLOCK_SIZE]

        # Criptografa o bloco
        encrypted += encrypt_block(block, key)

    # Salva o resultado no arquivo de saída
    with open(output_file, 'wb') as f:
        f.write(encrypted)