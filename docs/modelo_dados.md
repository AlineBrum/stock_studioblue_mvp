\# Modelo de Dados — v0.1.0



Este documento descreve a estrutura inicial dos dados do \*\*Stock\_StudioBlue\_MVP\*\*, baseada na planilha validada no Google Sheets com 44 produtos reais do Studio Blue.



\## Visão Geral



Na versão `0.1.0`, o foco principal está na aba \*\*Produtos\*\*, que contém o estado atual do estoque necessário para responder às perguntas de negócio desta versão. A aba \*\*Movimentações\*\* já está prevista na estrutura da planilha e será formatada e preenchida nas próximas etapas de evolução.



\---



\## 1. Aba `Produtos`



Armazena o estado atual de cada item do estoque.



| Coluna | Descrição | Tipo / Valores Permitidos | Regra de Negócio |

| :--- | :--- | :--- | :--- |

| `id` | Identificador único do produto | Número inteiro | Chave de identificação do item |

| `nome` | Nome descritivo do produto | Texto | Obrigatório |

| `categoria` | Classificação do item | `quimico`, `descartável`, `acessorio`, `equipamento` | Padronizado via lista suspensa |

| `custo` | Valor unitário de aquisição (R$) | Número decimal | Base para cálculo financeiro |

| `unidade` | Unidade de medida | `unidade`, `pacote` | Padronizado via lista suspensa |

| `quantidade\_min` | Estoque mínimo de segurança | Número inteiro | Limite que dispara alerta de compra |

| `quantidade\_atual` | Saldo físico disponível hoje | Número inteiro | Saldo atual em estoque |

| `status` | Situação de reposição | `OK`, `REPOR` | Se `quantidade\_atual <= quantidade\_min`, então `REPOR`; caso contrário, `OK` |

| `valor\_estoque` | Valor financeiro imobilizado (R$) | Número decimal | Calculado por: `quantidade\_atual \* custo` |



\---



\## 2. Aba `Movimentações` (Prevista para evolução futura)



Estrutura planejada para registrar o histórico de entrada e saída dos produtos ao longo do tempo.



| Coluna | Descrição | Tipo / Valores Permitidos | Observação |

| :--- | :--- | :--- | :--- |

| `data` | Data da movimentação | Data | Registro cronológico |

| `produto` | Item movimentado | Texto | Vinculado aos produtos cadastrados na aba `Produtos` |

| `tipo` | Natureza da operação | `Compra` (entrada), `Consumo` (saída) | Define se soma ou subtrai do saldo |

| `quantidade` | Quantidade movimentada | Número inteiro | Valor positivo |

| `observação` | Detalhes adicionais | Texto livre | Opcional (ex.: origem da compra ou contexto) |



\---



\## 3. Decisões de Escopo e Limitações dos Dados



Para manter a simplicidade da `v0.1.0`, foram tomadas as seguintes decisões:

\- \*\*Campos omitidos intencionalmente:\*\* `fornecedor`, `validade` e `localização física` não fazem parte do escopo inicial por não responderem às perguntas prioritárias desta versão.

\- \*\*Contexto histórico:\*\* Os valores financeiros registrados na base inicial representam um retrato histórico da planilha original (44 produtos cadastrados) e podem conter itens desatualizados.

\- \*\*Integridade dos registros:\*\* A aba `Movimentações` será formatada e preenchida exclusivamente com dados reais recuperados em versões futuras, sem geração de dados fictícios.

