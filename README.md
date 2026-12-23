# Tech Challenge — Fase 3 (IAST)
## Predição e Inteligência Analítica para Alfabetização no Brasil

> Repositório em construção. Este README segue a estrutura exigida pelo desafio e deve ser preenchido conforme o projeto avança — ver `docs/plano_execucao.md` (ou o plano de execução compartilhado com a equipe) para o cronograma e o checklist de conformidade técnica.

## Contexto do problema

_Descrever aqui o problema da alfabetização infantil no Brasil e por que ele é relevante para políticas públicas educacionais._

## Objetivo analítico

_Descrever o objetivo: prever se um aluno/município será considerado alfabetizado ou não alfabetizado, a partir de variáveis educacionais, territoriais e socioeconômicas._

## Descrição da base utilizada

- **Fonte principal:** camada Gold construída no Tech Challenge da Fase 2 (Indicador Criança Alfabetizada, metas nacionais/estaduais/municipais, dados territoriais, socioeconômicos, educacionais complementares, indicadores populacionais e temporais).
- **Fontes externas (opcionais):** IBGE, Censo Escolar, FUNDEB, PNAD, Atlas do Desenvolvimento Humano, Cadastro Único.
- _Detalhar aqui o dicionário de dados final utilizado, período coberto e granularidade (aluno/escola/município)._

## Etapas de modelagem

1. Análise exploratória (`notebooks/01_eda.ipynb`)
2. Engenharia de atributos e pré-processamento (`notebooks/02_feature_engineering.ipynb`, `src/preprocessing/`)
3. Treinamento e validação de modelos (`notebooks/03_modelagem.ipynb`, `src/modeling/`)
4. Avaliação e interpretabilidade (`src/evaluation/`)

Pipeline construído em scikit-learn, com pré-processamento (imputação, transformação numérica/categórica) integrado diretamente ao modelo via `Pipeline`, split treino/validação/teste realizado antes de qualquer ajuste de transformadores, e validação cruzada estratificada para garantir generalização.

## Escolha do algoritmo

_Descrever os modelos testados (baseline e candidatos), critérios de comparação e o motivo da escolha do modelo final._

## Métricas de avaliação

| Modelo | Accuracy | Precision | Recall | F1 | ROC-AUC |
|---|---|---|---|---|---|
| Baseline (Regressão Logística) | | | | | |
| Modelo final | | | | | |

## Interpretação dos resultados

_Resumo dos resultados de Feature Importance e SHAP Values — quais variáveis mais influenciam a predição e em que direção._

## Insights encontrados

_Principais achados da EDA e da modelagem, traduzidos em linguagem de negócio._

## Limitações do projeto

_Ex.: qualidade/cobertura dos dados da camada Gold, viés de representatividade regional, causalidade vs. correlação, período de dados disponível._

## Aplicação prática para políticas públicas

_Como o modelo pode apoiar gestores públicos: identificação de municípios de risco, priorização de investimento, monitoramento de metas._

## Possíveis evoluções futuras

_Ex.: modelos de série temporal, granularidade por escola, novas fontes de dados, dashboard de monitoramento contínuo._

---

## Como rodar o projeto

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter notebook notebooks/01_eda.ipynb
```

## Estrutura do repositório

```
tech-challenge-fase3/
├── data/            # dados brutos (raw) e processados (não versionados em raw/processed)
├── notebooks/        # 01_eda, 02_feature_engineering, 03_modelagem
├── src/
│   ├── preprocessing/   # pipeline de imputação/transformação/encoding
│   ├── modeling/        # construção e treino dos modelos
│   ├── evaluation/       # métricas e interpretabilidade (SHAP)
│   └── visualization/    # gráficos de apoio
├── reports/           # decisões analíticas e documentação técnica
├── images/             # figuras exportadas para README/vídeo
├── requirements.txt
└── .gitignore
```

## Página de demonstração

A pasta `site/` tem uma página estática (HTML, CSS e JavaScript, sem build) que apresenta o pipeline, o plano e as perguntas de negócio enquanto o projeto está em construção. Quando o modelo final estiver treinado, as métricas e os gráficos de `images/` podem entrar nela.

Para publicar na Vercel, importe o repositório sem mudar nada: o `vercel.json` da raiz não instala nem builda nada e serve só a pasta `site/`. Para ver localmente: `python -m http.server -d site 8000`. O código em `src/` e os notebooks não dependem dessa pasta.

## Equipe

| Nome | Papel |
|---|---|
| | |

## Entregáveis

- [ ] Repositório Git completo (histórico de commits, branches, PRs)
- [ ] Código-fonte organizado
- [ ] Notebooks/scripts
- [ ] README detalhado (este documento)
- [ ] Documentação técnica (`reports/`)
- [ ] Vídeo executivo (até 5 min)
- [ ] Pipeline reproduzível
- [ ] Análises e visualizações
