# Sistema de Controle de Atendimentos

Projeto Integrador – Laboratório de Programação  
Curso: Análise e Desenvolvimento de Sistemas  
Instituição: Universidade Santo Amaro (UNISA)

## 1. Sobre o projeto

O Sistema de Controle de Atendimentos é uma aplicação desenvolvida em Python para auxiliar uma pequena empresa prestadora de serviços na organização e no acompanhamento dos atendimentos realizados.

O sistema permite cadastrar clientes, consultar atendimentos, atualizar situações e organizar uma fila de serviços pendentes.

## 2. Objetivo

Desenvolver uma aplicação simples, executada pelo terminal, que facilite o controle dos atendimentos, permitindo armazenar informações, acompanhar o andamento dos serviços e organizar a ordem de atendimento.

## 3. Funcionalidades

O sistema possui as seguintes funcionalidades:

- Cadastro de novos atendimentos;
- Listagem de todos os atendimentos cadastrados;
- Busca de atendimento pelo código;
- Atualização do status do atendimento;
- Ordenação dos atendimentos por código;
- Visualização da fila de atendimentos pendentes;
- Chamada do próximo atendimento da fila;
- Consulta de resumo dos atendimentos;
- Armazenamento dos dados em arquivo CSV.

## 4. Organização da fila FIFO

O sistema utiliza o conceito de FIFO (First In, First Out), que significa Primeiro a Entrar, Primeiro a Sair.

Na prática, o primeiro atendimento registrado como pendente será o primeiro a ser chamado.

Quando o próximo atendimento é chamado, seu status é atualizado para "Em andamento", e ele deixa a fila de pendentes.

A estrutura de fila é implementada utilizando `deque`, da biblioteca `collections` do Python.

## 5. Status dos atendimentos

Cada atendimento pode apresentar um dos seguintes status:

- Pendente;
- Em andamento;
- Concluído.

Esses status permitem acompanhar a situação de cada serviço solicitado.

## 6. Tecnologias utilizadas

- Linguagem de programação: Python;
- Biblioteca csv: utilizada para armazenamento e leitura dos dados;
- Biblioteca os: utilizada para operações com arquivos;
- Biblioteca collections: utilizada na implementação da fila FIFO por meio de deque;
- Arquivo CSV: utilizado para persistência dos dados.

O projeto utiliza bibliotecas padrão do Python, sem necessidade de instalar dependências externas.

## 7. Estrutura dos arquivos

O projeto é organizado da seguinte forma:

- `atendimento.py`: arquivo principal da aplicação;
- `atendimentos.csv`: arquivo utilizado para armazenar os registros dos atendimentos;
- `README.md`: documentação do projeto.

O arquivo CSV é criado automaticamente pelo sistema quando necessário.

## 8. Como executar o projeto

1. Instale o Python no computador.
2. Baixe ou clone este repositório.
3. Abra o terminal na pasta do projeto.
4. Execute o comando:

```bash
python atendimento.py
```

No Windows, também é possível utilizar:

```bash
py atendimento.py
```

5. O menu principal será apresentado no terminal.
6. Escolha a opção desejada digitando o número correspondente.

## 9. Armazenamento dos dados

Os dados dos atendimentos são armazenados em um arquivo CSV, permitindo que os registros sejam mantidos mesmo após o encerramento do programa.

Ao iniciar novamente a aplicação, o sistema carrega os dados armazenados para dar continuidade ao controle dos atendimentos.

## 10. Considerações finais

O desenvolvimento deste projeto possibilitou aplicar conceitos fundamentais de programação, como variáveis, listas, funções, estruturas condicionais, estruturas de repetição, manipulação de arquivos e estruturas de dados.

A implementação da fila FIFO demonstra a aplicação de uma estrutura de dados em uma situação prática, contribuindo para a organização e o gerenciamento dos atendimentos.

---

## Autoria

Graziella Leite

Curso: Análise e Desenvolvimento de Sistemas  
Instituição: Universidade Santo Amaro (UNISA)
