# Dashboard de Vendas (TDE Streamlit)

Painel de BI interativo construído com Streamlit e Pandas: filtros de categoria, métricas em destaque, gráfico de evolução mensal e tabela de dados com exportação em CSV.

## Estrutura do projeto

```
TDE-streamlit/
├── meu_dashboard.py      # ponto de entrada: layout e interação (Streamlit)
├── requirements.txt      # dependências do projeto
├── data/
│   └── vendas.csv        # base de dados de vendas
├── src/
│   ├── data_loader.py    # leitura/preparação dos dados (com cache)
│   └── metrics.py        # cálculo de métricas e agregações
└── .streamlit/
    └── config.toml       # tema visual do app
```

## Executando localmente

```bash
cd TDE-streamlit
python -m venv .venv

# Windows
.venv\Scripts\activate

# Linux/macOS
source .venv/bin/activate

pip install -r requirements.txt
streamlit run meu_dashboard.py
```

O app abre em `http://localhost:8501`. A pasta `.venv/` é local e não é versionada (veja `.gitignore`).

## Publicando no Streamlit Community Cloud

1. Faça commit e push desta pasta (`meu_dashboard.py`, `data/vendas.csv`, `requirements.txt`, `src/`) para um repositório no GitHub.
2. Acesse [share.streamlit.io](https://share.streamlit.io) e conecte sua conta do GitHub.
3. Clique em "New app", selecione o repositório e a branch.
4. Em "Main file path", informe `TDE-streamlit/meu_dashboard.py` (ajuste o caminho caso o app esteja na raiz do repositório escolhido).
5. Clique em "Deploy". Em poucos minutos a plataforma gera um link público do dashboard.
