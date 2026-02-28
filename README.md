# 🔐 Implementação de Cifra de Bloco Personalizada em Python

## 📌 Descrição do Projeto

Este projeto implementa uma cifra de bloco simétrica desenvolvida manualmente em Python, com suporte à criptografia e descriptografia de arquivos binários (como imagens, PDFs, textos, etc).

A implementação segue o modelo de uma cifra de bloco clássica, operando em blocos de 16 bytes, incluindo:

- Geração de chave
- Operação XOR
- Substituição
- Permutação
- Padding PKCS#7
- Processamento binário de arquivos

O objetivo é demonstrar, na prática, os conceitos fundamentais de criptografia simétrica.

---

## 🧠 Conceitos Criptográficos Utilizados

### 🔹 1. Cifra de Bloco

A cifra opera sobre blocos fixos de 16 bytes.  
Cada bloco passa por uma sequência de transformações reversíveis.

Esse modelo é semelhante ao funcionamento estrutural do AES.

---

### 🔹 2. Geração de Chave

A chave fornecida pelo usuário é convertida para 16 bytes:

- Se maior que 16 → truncada
- Se menor que 16 → preenchida com bytes `\0`

Isso garante tamanho fixo de chave.

---

### 🔹 3. Estrutura da Criptografia

Cada bloco passa pelas seguintes etapas:

1. XOR com a chave
2. Substituição (+17 módulo 256)
3. Permutação (inversão dos bytes)
4. XOR final com a chave

