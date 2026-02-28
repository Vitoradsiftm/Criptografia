# Importa a função para remover o padding PKCS#7
# e o tamanho do bloco (16 bytes)
from padding import pkcs7_unpad, BLOCK_SIZE

# Importa a função que gera a chave de 16 bytes
from cipher import generate_key


# ================================
# OPERAÇÃO XOR ENTRE BLOCO E CHAVE
# ================================
def xor_block(block, key):
    # Realiza XOR byte a byte entre o bloco e a chave
    # XOR é reversível, por isso a mesma função é usada na criptografia e na descriptografia
    return bytes([b ^ k for b, k in zip(block, key)])


# ================================
# SUBSTITUIÇÃO INVERSA
# ================================
def inverse_substitute(block):
    # Na criptografia somamos 17 em cada byte
    # Para desfazer, subtraímos 17
    # O % 256 garante que continue dentro do intervalo de 0 a 255
    return bytes([(b - 17) % 256 for b in block])


# ================================
# PERMUTAÇÃO INVERSA
# ================================
def inverse_permute(block):
    # Na criptografia invertíamos os bytes
    # Como inverter duas vezes retorna ao original,
    # usamos o mesmo comando
    return block[::-1]


# ================================
# DESCRIPTOGRAFIA DE UM BLOCO (16 bytes)
# ================================
def decrypt_block(block, key):

    # Ordem inversa da criptografia

    # Etapa 1: XOR com a chave
    block = xor_block(block, key)

    # Etapa 2: Desfaz a permutação
    block = inverse_permute(block)

    # Etapa 3: Desfaz a substituição
    block = inverse_substitute(block)

    # Etapa 4: XOR final com a chave
    block = xor_block(block, key)

    # Retorna o bloco descriptografado
    return block


# ================================
# DESCRIPTOGRAFIA DO ARQUIVO
# ================================
def decrypt_file(input_file, output_file, key):

    # Gera chave com exatamente 16 bytes
    key = generate_key(key)

    # Abre o arquivo criptografado em modo binário
    with open(input_file, 'rb') as f:
        data = f.read()

    # Inicializa variável para armazenar os dados descriptografados
    decrypted = b''

    # Percorre o arquivo em blocos de 16 bytes
    for i in range(0, len(data), BLOCK_SIZE):

        # Extrai um bloco
        block = data[i:i+BLOCK_SIZE]

        # Descriptografa o bloco
        decrypted += decrypt_block(block, key)

    # Remove o padding PKCS#7
    # Isso retorna o arquivo ao tamanho original
    decrypted = pkcs7_unpad(decrypted)

    # Salva o arquivo recuperado
    with open(output_file, 'wb') as f:
        f.write(decrypted)