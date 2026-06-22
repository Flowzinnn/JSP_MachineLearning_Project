# Frontend — Estimador de Salário

Interface web estática (HTML/CSS/JS puro, sem build step) que envia o perfil profissional informado
pelo usuário para a API e exibe o salário estimado retornado pelo modelo.

## Arquivos

- `index.html`: estrutura da página e formulário de entrada
- `styles.css`: estilos
- `app.js`: preenche os campos de seleção, envia a requisição `POST /api/v1/predictions/salary` e
  renderiza o resultado (ou a mensagem de erro)

## Como rodar

Este frontend é servido pelo próprio backend FastAPI (não precisa de servidor separado). Suba a API
a partir da raiz do projeto:

```bash
uvicorn app.main:app --reload
```

E acesse **http://localhost:8000/**.

## Campos do formulário

Cargo, anos de experiência, formação, quantidade de habilidades, setor/indústria, porte da empresa,
localização, modelo de trabalho (presencial/híbrido/remoto) e certificações — correspondem
exatamente às features usadas no treinamento do modelo (`app/ml/feature_schema.py`).
