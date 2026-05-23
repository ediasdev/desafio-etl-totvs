# Projeto ETL com Python - Bootcamp TOTVS

## Descrição

Este projeto foi desenvolvido como desafio prático do Bootcamp TOTVS, no curso de Introdução a Bancos de Dados Relacionais e ETL, utilizando como base o laboratório apresentado na plataforma DIO.

O objetivo do desafio é construir um projeto de portfólio aplicando conceitos de Ciência de Dados e Python, demonstrando na prática o funcionamento do processo ETL:

- Extract (Extração)
- Transform (Transformação)
- Load (Carregamento)

Devido à possível indisponibilidade da API utilizada no laboratório original, foi adotada a abordagem alternativa recomendada pelo próprio desafio: utilização de um arquivo CSV local contendo dados fictícios de usuários.

O sistema lê os dados do arquivo CSV, realiza o processamento das informações, gera mensagens personalizadas automaticamente utilizando Python e salva os dados transformados em um novo arquivo.

---

## Tecnologias Utilizadas

- Python
- Pandas
- CSV

---

## Fluxo ETL do Projeto

### Extração
Leitura dos dados do arquivo `usuarios.csv`.

### Transformação
Criação automática de mensagens personalizadas para cada usuário.

### Carregamento
Geração do arquivo `usuarios_atualizados.csv` contendo os dados processados.

---

## Como Executar

```bash
pip install -r requirements.txt

python desafio_etl.py

