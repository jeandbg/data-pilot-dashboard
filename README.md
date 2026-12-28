# Data Pilot

<p align="center">
  <strong>Do dado bruto à decisão: um painel de vendas com métricas e um copiloto de análise em linguagem natural.</strong>
</p>

<p align="center">
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white" alt="Python 3.12"></a>
  <a href="https://streamlit.io/"><img src="https://img.shields.io/badge/Streamlit-app-FF4B4B?logo=streamlit&logoColor=white" alt="Streamlit"></a>
  <a href="https://pandas.pydata.org/"><img src="https://img.shields.io/badge/Pandas-data%20analysis-150458?logo=pandas&logoColor=white" alt="Pandas"></a>
  <a href="https://plotly.com/python/"><img src="https://img.shields.io/badge/Plotly-charts-3F4F75?logo=plotly&logoColor=white" alt="Plotly"></a>
  <a href="https://openrouter.ai/"><img src="https://img.shields.io/badge/OpenRouter-LLM%20API-6366F1" alt="OpenRouter"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-green.svg" alt="Licença MIT"></a>
</p>

<p align="center">
  <a href="https://github.com/jeandbg/data-pilot-dashboard">
    <img src="https://img.shields.io/badge/↗%20Ver%20repositório-GitHub-181717?logo=github&logoColor=white" alt="Ver repositório no GitHub">
  </a>
  <a href="#-como-executar">
    <img src="https://img.shields.io/badge/▶%20Executar-localmente-25B79A" alt="Instruções para executar localmente">
  </a>
</p>

**Data Pilot** é um projeto de estudo e portfólio desenvolvido como projeto final do bootcamp Santander-DIO. A aplicação transforma um arquivo de vendas em um dashboard interativo e oferece um chatbot que consulta métricas calculadas em Python por meio de ferramentas específicas.

> Projeto educacional para exploração de dados de vendas. O repositório inclui um dataset de demonstração; não utilize dados pessoais, confidenciais ou de produção.

**[Visão geral](#-visão-geral) · [Demonstração](#-demonstração) · [Arquitetura](#-arquitetura) · [Como executar](#-como-executar) · [Métricas](#-métricas-e-dados) · [Chatbot](#-chatbot-e-tools)**

## ✨ Visão geral

O Data Pilot reúne duas formas de explorar o mesmo conjunto de dados:

- **Dashboard:** receita total, quantidade de pedidos, ticket médio e evolução mensal da receita.
- **Filtros interativos:** seleção de categorias para atualizar os indicadores e o gráfico.
- **Chatbot:** perguntas em português respondidas a partir de ferramentas que calculam os dados do projeto.
- **Pipeline de dados:** limpeza e preparação do CSV antes de sua utilização pela aplicação.
- **Métricas reutilizáveis:** funções de negócio isoladas da interface, compartilhadas pelo painel e pelo agente.

## 🖥️ Demonstração

### Painel de vendas

![Dashboard Data Pilot com indicadores de vendas, filtro por categorias e gráfico mensal](docs/images/dashboard.png)

### Chatbot Data Pilot

![Tela do chatbot Data Pilot para perguntas sobre os indicadores](docs/images/chatbot.png)

> As capturas mostram a interface local com o dataset incluído no repositório. O projeto não possui uma URL pública de demonstração configurada.

## 🧭 Arquitetura

```mermaid
flowchart LR
    CSV[("data/sales.csv")] --> ETL["preprocess.py<br/>Pandas: limpeza e preparação"]
    ETL --> CLEAN[("data/sales_clean.csv")]
    CLEAN --> APP["app.py<br/>Interface Streamlit"]
    APP --> METRICS["metrics.py<br/>Métricas de vendas"]
    METRICS --> DASH["Dashboard<br/>cards, filtros e gráficos"]
    USER["Pessoa usuária"] --> APP
    APP --> CHAT["Chatbot Data Pilot"]
    CHAT --> LLM["llm.py<br/>Agente e tools"]
    LLM <-->|"pergunta e resposta"| API["OpenRouter<br/>modelo configurado"]
    LLM --> TOOLS["Execução controlada<br/>das tools"]
    TOOLS --> METRICS
```

### Responsabilidade dos módulos

| Arquivo | Responsabilidade |
| --- | --- |
| [`main.py`](main.py) | Ponto de entrada: importa e executa `main()` da aplicação. |
| [`src/preprocess.py`](src/preprocess.py) | Lê `data/sales.csv`, trata datas e status, remove duplicatas, calcula receita por linha e grava `data/sales_clean.csv`. |
| [`src/metrics.py`](src/metrics.py) | Implementa os cálculos de vendas usados no dashboard e pelo chatbot. |
| [`src/app.py`](src/app.py) | Monta a interface Streamlit, filtros, indicadores, gráfico mensal e tela de chat. |
| [`src/llm.py`](src/llm.py) | Configura a integração com OpenRouter, declara as tools e encaminha as chamadas aos cálculos em Python. |

```text
data-pilot-dashboard/
├── data/
│   ├── sales.csv                 # Dados de origem
│   └── sales_clean.csv           # Dados preparados para o app
├── docs/
│   └── images/                   # Capturas de tela do projeto
├── src/
│   ├── app.py                    # Interface e fluxo da aplicação
│   ├── llm.py                    # Agente, integração e tools
│   ├── metrics.py                # Indicadores e agregações
│   └── preprocess.py             # Pipeline de preparação dos dados
├── .env.example                  # Modelo das variáveis de ambiente
├── .gitignore
├── LICENSE
├── main.py                       # Inicialização do app
├── pyproject.toml                # Projeto e dependências
├── uv.lock                       # Versões resolvidas
└── README.md
```

## 📊 Métricas e dados

As funções em `src/metrics.py` consideram **pedidos concluídos** (`status == "concluido"`) para receita, pedidos, ticket médio, produtos vendidos e clientes únicos.

| Indicador | Como é calculado |
| --- | --- |
| Receita total | Soma da receita dos registros de pedidos concluídos. |
| Pedidos | Contagem de `pedido_id` distintos entre pedidos concluídos. |
| Ticket médio | Receita total dividida pela quantidade de pedidos concluídos; retorna zero se não houver pedidos. |
| Produtos vendidos | Soma de `quantidade` dos pedidos concluídos. |
| Clientes únicos | Contagem de `cliente_id` distintos entre pedidos concluídos. |
| Taxa de cancelamento | Pedidos cancelados distintos ÷ pedidos distintos no conjunto × 100. |
| Receita mensal | Soma da receita dos pedidos concluídos, agrupada pelo mês. |

O dataset de origem possui 500 registros e as seguintes colunas:

| Campo | Descrição |
| --- | --- |
| `pedido_id` | Identificador do pedido. |
| `data` | Data do pedido. |
| `produto` | Produto vendido. |
| `categoria` | Categoria usada no filtro do dashboard. |
| `cliente_id` | Identificador do cliente. |
| `cidade` | Cidade associada ao pedido. |
| `canal` | Canal de venda. |
| `quantidade` | Quantidade de itens no registro. |
| `preco_unitario` | Preço unitário do produto. |
| `status` | Situação do pedido. |

### Etapas do pré-processamento

O script `src/preprocess.py` prepara o arquivo de entrada para o app:

1. Converte `data` para data e cria a coluna `mes` no formato `AAAA-MM`.
2. Remove espaços ao redor do `status` e padroniza o texto em minúsculas.
3. Remove linhas duplicadas.
4. Calcula `receita` como `quantidade × preco_unitario`.
5. Exporta o resultado em `data/sales_clean.csv`, separado por ponto e vírgula e com vírgula decimal.

## 🤖 Chatbot e tools

O agente usa o SDK de **OpenRouter** e as chamadas de ferramentas (*tool calling*) para buscar resultados nos cálculos do próprio projeto. As tools disponíveis são:

| Tool | O que consulta |
| --- | --- |
| `sales_summary` | Pedidos concluídos, receita total, pedidos, produtos vendidos, clientes únicos e ticket médio. |
| `monthly_revenue` | Receita de pedidos concluídos agrupada por mês. |
| `cancellation_rate` | Taxa de cancelamento dos pedidos. |

Experimente perguntas como:

- “Qual foi a receita total e quantos pedidos foram concluídos?”
- “Como a receita evoluiu mês a mês?”
- “Qual é a taxa de cancelamento?”
- “Quantos produtos foram vendidos e quantos clientes compraram?”

As respostas dependem dos dados e das ferramentas disponíveis. O modelo não substitui a validação dos números no dashboard.

## 🚀 Como executar

### Pré-requisitos

- Python **3.12**.
- [uv](https://docs.astral.sh/uv/getting-started/installation/) para instalar o projeto a partir do `pyproject.toml` e do `uv.lock`.
- Uma chave de API do [OpenRouter](https://openrouter.ai/keys) para usar o chatbot.

O dashboard pode ser aberto sem chave de API; a integração com o modelo exige conexão com a internet e uma chave válida.

### 1. Clone o repositório

```bash
git clone https://github.com/jeandbg/data-pilot-dashboard.git
cd data-pilot-dashboard
```

### 2. Instale as dependências

```bash
uv sync --frozen
```

### 3. Configure a API do chatbot

Crie seu arquivo local `.env` a partir do exemplo:

**Linux / macOS**

```bash
cp .env.example .env
```

**Windows PowerShell**

```powershell
Copy-Item .env.example .env
```

Edite `.env` e informe sua chave:

```dotenv
OPENROUTER_API_KEY=sua_chave_aqui
OPENROUTER_MODEL=~openai/gpt-mini-latest
```

| Variável | Descrição |
| --- | --- |
| `OPENROUTER_API_KEY` | Chave necessária para enviar perguntas ao OpenRouter. |
| `OPENROUTER_MODEL` | Modelo usado pelo agente. Se omitida, o código utiliza `~openai/gpt-mini-latest`. |

> **Segurança:** nunca publique sua chave ou o arquivo `.env`. O `.gitignore` exclui arquivos de ambiente locais; somente `.env.example` deve ser versionado. Verifique preço, disponibilidade e limites do modelo escolhido no OpenRouter.

### 4. Inicie o Streamlit

Na raiz do projeto:

```bash
uv run streamlit run main.py
```

Abra [http://localhost:8501](http://localhost:8501) no navegador.

### Regerar os dados preparados

O arquivo `data/sales_clean.csv` já acompanha o repositório. Para executar novamente o pré-processamento a partir do CSV original:

```bash
uv run python src/preprocess.py
```

Execute o comando a partir da raiz do projeto, pois os caminhos dos arquivos são relativos a ela.

## 🧰 Tecnologias

| Tecnologia | Uso no projeto |
| --- | --- |
| [Python 3.12](https://www.python.org/) | Linguagem e lógica das métricas. |
| [Pandas](https://pandas.pydata.org/) | Leitura, transformação e agregação dos dados. |
| [Streamlit](https://streamlit.io/) | Aplicação web interativa. |
| [Plotly Express](https://plotly.com/python/plotly-express/) | Gráfico de receita mensal. |
| [OpenRouter SDK](https://openrouter.ai/docs) | Acesso ao modelo e chamadas de tools. |
| [python-dotenv](https://pypi.org/project/python-dotenv/) | Leitura das variáveis locais do arquivo `.env`. |
| [uv](https://docs.astral.sh/uv/) | Gerenciamento do ambiente e das dependências. |

## 🔒 Limitações e privacidade

- Projeto educacional e de portfólio; não foi desenvolvido para uso em produção ou para decisões financeiras.
- Ao usar o chatbot, a pergunta e os dados calculados enviados ao modelo são processados pelo provedor configurado. Consulte as políticas do OpenRouter e do modelo utilizado.
- Use apenas dados fictícios ou autorizados. Não envie informações pessoais, confidenciais ou dados de clientes reais.
- Respostas em linguagem natural podem conter erros de interpretação. Confira os valores nos indicadores e nos dados.
- A disponibilidade, o custo e os limites dependem da chave e do modelo configurado no OpenRouter.

## 🎓 Contexto e licença

Projeto de estudo desenvolvido no bootcamp Santander-DIO para praticar pré-processamento de dados, métricas de negócio, visualização e integração de agentes de IA com ferramentas.

Distribuído sob a licença [MIT](LICENSE).

---

<p align="center">
  Feito para aprender, explorar dados e transformar métricas em conversas.
</p>
