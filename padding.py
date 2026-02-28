# Define o tamanho do bloco
# AES utiliza blocos de 16 bytes, então seguimos o mesmo padrão
BLOCK_SIZE = 16


# ================================
# FUNÇÃO DE PADDING PKCS#7
# ================================
def pkcs7_pad(data):

    # Calcula quantos bytes faltam para completar o bloco de 16
    # Exemplo:
    # Se o arquivo tiver 30 bytes:
    # 30 % 16 = 14 → faltam 2 bytes
    padding_len = BLOCK_SIZE - (len(data) % BLOCK_SIZE)

    # Cria os bytes de preenchimento
    # Exemplo: se faltam 2 bytes:
    # adiciona: 02 02
    padding = bytes([padding_len] * padding_len)

    # Retorna os dados originais + padding
    return data + padding


# ================================
# REMOÇÃO DO PADDING PKCS#7
# ================================
def pkcs7_unpad(data):

    # O último byte indica quantos bytes foram adicionados
    padding_len = data[-1]

    # Verifica se o valor é válido
    # Não pode ser menor que 1 nem maior que 16
    if padding_len < 1 or padding_len > BLOCK_SIZE:
        raise ValueError("Padding inválido")

    # Verifica se todos os bytes finais
    # realmente possuem o mesmo valor
    for i in range(1, padding_len + 1):
        if data[-i] != padding_len:
            raise ValueError("Padding corrompido")

    # Remove os bytes adicionados
    return data[:-padding_len]