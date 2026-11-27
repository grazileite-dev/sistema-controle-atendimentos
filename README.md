# Sistema de Controle de Atendimentos

Projeto Integrador – Laboratório de Programação  
Curso: Análise e Desenvolvimento de Sistemas  
Instituição: Universidade Santo Amaro (UNISA)

## 1. Sobre o projeto

O Sistema de Controle de Atendimentos é uma aplicação desenvolvida em Python com o objetivo de auxiliar na organização e no acompanhamento de solicitações de serviços.

O sistema foi desenvolvido como parte do Projeto Integrador da disciplina Laboratório de Programação, utilizando conceitos fundamentais de lógica de programação e estruturas de dados.

## 2. Problema identificado

Pequenas empresas que prestam serviços podem enfrentar dificuldades para organizar os atendimentos realizados, acompanhar solicitações pendentes e localizar informações de clientes.

O controle manual dessas informações pode dificultar o acompanhamento dos serviços e aumentar o risco de perda de registros.

## 3. Objetivo

Desenvolver um sistema simples que permita cadastrar, consultar e acompanhar atendimentos, facilitando a organização das informações e o controle dos serviços solicitados.

## 4. Funcionalidades

O sistema possui as seguintes funcionalidades:

- Cadastro de atendimentos;
- Listagem dos atendimentos cadastrados;
- Busca de atendimento pelo código;
- Atualização do status do atendimento;
- Organização dos atendimentos por código;
- Visualização da fila de atendimentos pendentes;
- Consulta do resumo dos atendimentos;
- Salvamento e carregamento dos registros em arquivo CSV.

## 5. Tecnologias utilizadas

- Linguagem de programação Python;
- Biblioteca csv para manipulação dos registros;
- Biblioteca os para verificação de arquivos;
- Arquivo CSV para armazenamento dos atendimentos.

## 6. Estrutura dos registros

Cada atendimento contém as seguintes informações:

- Código do atendimento;
- Nome do cliente;
- Data do atendimento;
- Serviço solicitado;
- Status do atendimento.

Os status disponíveis são:

- Pendente;
- Em andamento;
- Concluído.

## 7. Como executar o sistema

1. Instale o Python no computador.
2. Baixe o arquivo atendimento.py deste repositório.
3. Abra o PowerShell na pasta onde o arquivo foi salvo.
4. Execute o comando:

python atendimento.py

Os registros são armazenados no arquivo atendimentos.csv, permitindo que os dados sejam carregados novamente quando o sistema for iniciado.

## 8. Autoria

Desenvolvido por: Graziella Leite  
Curso: Análise e Desenvolvimento de Sistemas  
Instituição: Universidade Santo Amaro (UNISA)  
Projeto: Projeto Integrador – Laboratório de Programação

## 9. Repositório

https://github.com/grazileite-dev/sistema-controle-atendimentos
