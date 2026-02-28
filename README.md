# 🔐 Block Cipher Project (Baseado em AES)

Este projeto implementa um algoritmo de cifragem e decifragem baseado em cifras de bloco (AES), capaz de criptografar arquivos binários como imagens (.jpg/.png) e documentos (.pdf), sem o uso de bibliotecas de criptografia prontas.

## 📌 Fundamentação Teórica

A cifra de bloco é uma técnica criptográfica que divide os dados em blocos de tamanho fixo (16 bytes). Cada bloco passa por múltiplas transformações:

- XOR com chave
- Substituição de bytes
- Permutação
- Novamente XOR com chave

O algoritmo também utiliza padding PKCS#7 para garantir que o tamanho dos dados seja múltiplo de 16 bytes.

## 📦 Funcionalidades

- Criptografia de arquivos binários
- Decifragem com recuperação exata
- Chave definida pelo usuário
- Padding PKCS#7 implementado manualmente

## ▶️ Execução

Execute:

```bash
python main.py