# Stock_StudioBlue_MVP

Sistema inteligente de gestão de estoque para profissionais autônomos, desenvolvido a partir de um problema real, evoluindo continuamente e documentado desde sua primeira versão.

## Sobre o projeto

O Stock_StudioBlue_MVP nasceu da necessidade de resolver um problema vivenciado durante anos na rotina de uma profissional autônoma da área da beleza: controlar o estoque de materiais de forma simples, organizada e baseada em dados.

Este repositório documenta toda a evolução do projeto, desde sua primeira versão, registrando decisões, evolução do sistema e a implementação de cada nova funcionalidade.

## Objetivo da versão 0.1.0

Responder às seguintes perguntas:
- Quais produtos estão cadastrados?
- Quanto tenho de cada item?
- O que está acabando?
- Quais produtos precisam ser repostos?
- Quanto vale meu estoque atualmente?
- Quanto custa repor os itens abaixo do estoque mínimo?

## Situação atual

Versão atual: v0.2.0
🟢 Concluída e funcional (arquitetura modular, menu interativo no terminal, exportação de lista de compras e testes unitários automatizados)


## Estrutura do projeto

stock_studioblue_mvp/
├── README.md
├── data/
│   ├── produtos.csv          # Base real com 44 produtos cadastrados
│   └── lista_compras.csv     # Lista de reposição gerada automaticamente
├── docs/
│   ├── changelog.md
│   ├── modelo_dados.md
│   └── principios.md
└── src/
   ├── dados.py              # Leitura e escrita de arquivos CSV
│   ├── estoque.py            # Regras de negócio e consultas
│   └── main.py               # Menu interativo no terminal
└── tests/
    └── test_estoque.py       # Testes unitários automatizados

## Como executar

Pré-requisito: Python 3.10+ instalado (utiliza apenas bibliotecas nativas, sem dependências externas).

Para abrir o menu interativo: python src/main.py
Para rodar os testes automatizados: python -m unittest discover -s tests -v

## Roadmap

- [x] Definição do escopo inicial
- [x] Modelagem da planilha
- [x] Estrutura inicial do repositório
- [x] Documentação da versão 0.1.0
- [x] Leitura da planilha com Python
- [x] Primeiro relatório de estoque

## Documentação

Toda a evolução do projeto será documentada dentro deste repositório ([Princípios](docs/principios.md), [Modelo de Dados](docs/modelo_dados.md) e [Changelog](docs/changelog.md)).

Cada versão registrará:
- decisões de arquitetura;
- evolução do modelo de dados;
- funcionalidades implementadas;
- histórico de evolução do sistema.

## Licença

Em definição.
