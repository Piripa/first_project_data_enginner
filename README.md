# 🏗️ Projeto 0 — Pipeline ETL & Análise Exploratória (Olist E-commerce)

Pipeline de dados de ponta a ponta sobre o dataset público de e-commerce brasileiro da **Olist**. O projeto extrai dados brutos em CSV, aplica limpeza e engenharia de features, e entrega uma base analítica unificada em formato Parquet — acompanhada de uma análise exploratória (EDA) que responde a perguntas reais de negócio.

---

## 🔍 Principais Descobertas de Negócio

A análise exploratória partiu dos dados brutos e chegou a três conclusões acionáveis:

### 1. Cancelamentos acontecem em dois momentos distintos do funil
Dos **625 pedidos cancelados**, cerca de **22% (141 pedidos)** foram cancelados **antes mesmo de serem aprovados** (`order_approved_at` nulo) — indício de problemas no checkout ou na etapa de pagamento. Os **~78% restantes** foram aprovados e cancelados depois, um grupo que exige investigação separada, pois representa clientes que efetivaram a compra e ainda assim desistiram.
**Ação sugerida:** tratar os dois grupos com estratégias diferentes — otimização de checkout para o primeiro, e análise de causa-raiz (estoque, logística) para o segundo.

### 2. Os atrasos extremos foram um evento pontual de 2017, não sazonalidade
Os pedidos com tempo de entrega muito acima da média (mediana de 10 dias, mas cauda chegando a **209 dias**) concentram-se fortemente em **2017**, com pico em **março**. O ano de 2018 não repete o padrão, o que descarta sazonalidade e aponta para um **problema logístico pontual** daquele período.
**Ação sugerida:** investigar o que ocorreu na operação no primeiro semestre de 2017, sem tratar março como um mês cronicamente problemático.
**Ressalva analítica:** rankings por estado usam números absolutos — SP lidera em volume simplesmente por ter mais pedidos. Uma análise por *taxa* (atrasos ÷ total do estado) contaria uma história diferente.

### 3. "Brinquedos" tem sazonalidade de Natal — e a hipótese de Dia das Crianças foi refutada
Comparando o ranking de categorias de nov/dez com o do ano inteiro, **brinquedos sobe expressivamente no período de Natal**, enquanto `cama_mesa_banho` lidera o ano todo **sem** efeito sazonal (ou seja, sua liderança no Natal não é um fenômeno de época).
A hipótese de que brinquedos também teria pico em **outubro (Dia das Crianças)** foi **testada e refutada**: outubro aparece apenas na 9ª posição de vendas da categoria.
**Ação sugerida:** reforçar estoque e campanhas de brinquedos a partir de outubro para capturar a demanda concentrada em novembro e dezembro.

---

## 📂 Estrutura do Projeto

```
first_project/
├── data/
│   ├── raw/            # Dados brutos (CSVs originais do Olist) — não versionados
│   └── processed/      # Base analítica limpa em Parquet (saída do pipeline)
├── notebooks/
│   └── 01_exploracao.ipynb   # Análise exploratória e perguntas de negócio
├── src/
│   └── pipeline.py     # Pipeline ETL (Extract → Transform → Load)
├── .gitignore
├── requirements.txt
└── README.md
```

A separação segue o princípio **exploração vs. produção**: `notebooks/` contém a análise iterativa feita para humanos entenderem os dados; `src/` contém o código reproduzível que roda de forma automática e gera o dado limpo. A base em `data/processed/` é produzida uma vez pelo pipeline e reaproveitada pelas análises.

---

## ⚙️ O Pipeline ETL

O `src/pipeline.py` é organizado em três funções de responsabilidade única, orquestradas na ordem **Extract → Transform → Load**:

- **Extract** — leitura dos CSVs de `data/raw/` (orders, customers, order_items, products).
- **Transform** — conversão de colunas de data para `datetime`, criação de features (`tempo_entrega_dias`, `mes_compra`, `ano_compra`) e junção das quatro tabelas em uma base unificada.
- **Load** — gravação da base final em `data/processed/` no formato **Parquet**, que preserva os tipos das colunas (as datas continuam `datetime` na releitura, sem necessidade de reconversão) e reduz drasticamente o tamanho em disco frente ao CSV.

> **Nota sobre granularidade:** cada linha da base final representa **um item de pedido** (não um pedido). Pedidos com múltiplos itens aparecem em várias linhas. Para métricas por pedido (ex.: tempo médio de entrega), agregue por `order_id` antes de calcular, evitando dupla contagem.

---

## 🚀 Como Rodar

1. **Clone o repositório e entre na pasta:**
   ```bash
   git clone <url-do-repositorio>
   cd first_project
   ```

2. **Crie e ative o ambiente virtual:**
   ```bash
   python -m venv .venv
   # Windows
   .venv\Scripts\Activate.ps1
   # Linux / Mac
   source .venv/bin/activate
   ```

3. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Baixe o dataset** do Olist no Kaggle e coloque os CSVs em `data/raw/`:
   [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)

5. **Execute o pipeline** (a partir da raiz do projeto):
   ```bash
   python src/pipeline.py
   ```
   Ao final, a base analítica estará em `data/processed/olist_final_dataset.parquet`.

---

## 🛠️ Tecnologias

- **Python**
- **Pandas** — manipulação e transformação de dados
- **PyArrow** — engine de leitura/escrita Parquet
- **Matplotlib / Seaborn** — visualizações da análise exploratória
- **Jupyter** — ambiente da análise exploratória

---

## 📊 Fonte dos Dados

[Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) — Kaggle. Contém ~100 mil pedidos reais realizados na Olist entre 2016 e 2018.