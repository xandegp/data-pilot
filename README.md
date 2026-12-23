# Data Pilot

Painel de vendas em Python que também conversa: você pergunta em português, e um agente de IA responde com as métricas que o código calculou.

**O Python calcula, a IA só explica.** O modelo não recebe a tabela de vendas. Ele escolhe qual função chamar e responde com o resultado dela.

Projeto feito no desafio Data Pilot, da [DIO](https://www.dio.me/).

## Funcionalidades

- **Painel:** receita total, pedidos, ticket médio e receita média por cliente, com filtro por categoria.
- **Gráficos:** receita por mês e top 5 cidades por receita.
- **Chat:** perguntas em português sobre os indicadores.

Receita, pedidos e rankings consideram apenas pedidos concluídos.

## Dados

Os dados vêm de `data/sales.csv`, a planilha de vendas de uma loja usada nas aulas do desafio. São 500 pedidos de 2025, com produto, categoria, cliente, cidade, canal, quantidade, preço e status.

O script `src/preprocess.py` converte as datas, padroniza o status, remove duplicados e cria as colunas de mês e receita. O resultado fica em `data/sales_clean.csv`, com `;` como separador e vírgula como decimal.

## Prints

![Painel](docs/painel.png)

![Chat](docs/chat.png)

## Ferramentas do agente

| Ferramenta | O que retorna |
|---|---|
| `sales_summary` | Pedidos concluídos, receita total, produtos vendidos, clientes únicos e ticket médio |
| `monthly_revenue` | Receita por mês |
| `cancellation_rate` | Taxa de cancelamento, em percentual |
| `revenue_per_client` | Receita média por cliente |
| `top_cities` | As 5 cidades com maior receita |
| `top_products` | Os 5 produtos com mais unidades vendidas |

## Melhorias em relação às aulas

- **Métrica nova:** receita média por cliente, no painel e no chat.
- **Gráfico novo:** top 5 cidades por receita.
- **Perguntas novas:** `revenue_per_client`, `top_cities` e `top_products`.
- **Resposta mais confiável:** `sales_summary` avisa que só conta pedidos concluídos. Antes, a IA chegava a afirmar que não havia cancelamentos, quando a taxa é de 41%.

## Exemplos de perguntas

| Pergunta | Ferramenta consultada |
|---|---|
| Qual foi o produto mais vendido? | `top_products` |
| Quais cidades mais faturam? | `top_cities` |
| Quanto cada cliente gasta em média? | `revenue_per_client` |
| Qual a taxa de cancelamento? | `cancellation_rate` |
| Qual foi o melhor mês? | `monthly_revenue` |
| Resuma os principais resultados | `sales_summary` e outras, se a IA precisar |

## Como rodar

1. Instale as dependências:

   ```
   py -m pip install streamlit pandas plotly openrouter python-dotenv
   ```

2. Copie `.env.example` para `.env`:

   ```
   copy .env.example .env
   ```

   Preencha `OPENROUTER_API_KEY` com uma API key do [OpenRouter](https://openrouter.ai/keys). Uma Management key não funciona. O painel abre sem a chave; o chat, não.


3. Se quiser gerar de novo os dados limpos:

   ```
   py src/preprocess.py
   ```

4. Inicie o app na pasta do projeto:

   ```
   py -m streamlit run main.py
   ```

O modelo padrão, `openrouter/free`, é gratuito, tem limite de uso e varia de velocidade. Se uma resposta falhar, tente de novo. Ao trocar `OPENROUTER_MODEL`, escolha um modelo com suporte a chamada de ferramentas.

## Estrutura

| Arquivo | O que faz |
|---|---|
| `main.py` | Inicia o app |
| `src/app.py` | Telas do painel e do chat |
| `src/metrics.py` | Cálculo dos indicadores |
| `src/preprocess.py` | Limpeza dos dados: gera `sales_clean.csv` a partir de `sales.csv` |
| `llm.py` | Agente de IA e suas ferramentas |
| `data/` | Dados originais e limpos |
| `docs/` | Prints do app |

## Tecnologias

Python, Streamlit, pandas, Plotly e OpenRouter.
