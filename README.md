# Estimador de Salário — Projeto de Machine Learning

IFMS — Câmpus Três Lagoas | Tecnologia em Análise e Desenvolvimento de Sistemas
Disciplina: Machine Learning Aplicado | Etapa 3 — Modelagem e Implantação

Integrantes: Nicolas Wolf, Vinicius Antonio Lourençon, Ryan Lopes Hadas, Guilherme Alves Bispo

## Sobre o projeto

Sistema que estima o salário de um profissional de tecnologia a partir do seu perfil (cargo,
experiência, formação, habilidades, indústria, porte da empresa, localização, modelo de trabalho e
certificações). O modelo é uma regressão treinada sobre o
[Job Salary Prediction Dataset](https://www.kaggle.com/datasets/nalisha/job-salary-prediction-dataset)
(Kaggle).

Fluxo: **frontend (HTML/JS) → API (FastAPI) → modelo (scikit-learn) → predição → resposta ao usuário.**

## Project layout

- `ProjetoIF (1).ipynb`: notebook com EDA, treinamento, avaliação, cross-validation e exportação do modelo
- `app/`: aplicação FastAPI
  - `app/api/`: rotas e schemas (request/response)
  - `app/core/`: configurações e caminhos do projeto
  - `app/ml/`: schema de features e script de treinamento
  - `app/services/`: carregamento do modelo e predição
- `data/raw/`: dataset original (`job_salary_dataset.csv`)
- `models/`: modelo treinado (`salary_model.joblib`)
- `scripts/train_model.py`: re-treina o modelo via linha de comando
- `tests/`: testes automatizados (pytest) da API
- `frontend/`: interface web que consome a API e exibe a predição

## Como rodar o projeto localmente

1. Crie e ative um ambiente virtual Python 3.11+:

   ```bash
   python -m venv .venv
   .venv\Scripts\activate        # Windows
   source .venv/bin/activate     # Linux/Mac
   ```
2. Instale as dependências:

   ```bash
   pip install -r requirements.txt
   ```
3. (Opcional) Copie `.env.example` para `.env` e ajuste valores se necessário.
4. Garanta que o modelo treinado existe em `models/salary_model.joblib`. Caso não exista, treine com:

   ```bash
   python scripts/train_model.py
   ```

   (o dataset em `data/raw/job_salary_dataset.csv` precisa estar presente; ele também pode ser obtido
   executando a célula de carregamento do notebook, que usa `kagglehub`).
5. Inicie o servidor (API + frontend no mesmo processo):

   ```bash
   uvicorn app.main:app --reload
   ```
6. Acesse **http://localhost:8000/** no navegador para usar a interface, ou a documentação interativa
   da API em **http://localhost:8000/docs**.

## Testes automatizados

```bash
pytest tests/ -v
```

Cobre: health check, predição com payload válido, validação de campos obrigatórios e de tipos
inválidos, robustez a categorias desconhecidas, método HTTP incorreto e entrega dos arquivos do
frontend.

## Endpoints principais

| Método | Rota                           | Descrição                                                |
| ------- | ------------------------------ | ---------------------------------------------------------- |
| GET     | `/api/v1/health`             | Status da API e se o modelo está carregado                |
| POST    | `/api/v1/predictions/salary` | Recebe o perfil profissional e retorna o salário estimado |
| GET     | `/`                          | Interface web (frontend)                                   |
