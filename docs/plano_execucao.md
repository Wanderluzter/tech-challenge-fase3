# Plano de Execução — Tech Challenge Fase 3 (IAST)
## Predição e Inteligência Analítica para Alfabetização no Brasil

---

## 1. Objetivo e escopo

Construir um modelo supervisionado de classificação (alfabetizado / não alfabetizado) a partir da camada Gold da Fase 2, com pipeline reprodutível em Scikit-learn, interpretabilidade dos resultados e resposta a perguntas de negócio para políticas públicas. Entregáveis finais: repositório Git, README, notebooks/scripts, documentação técnica e vídeo executivo (≤5 min).

Princípio norteador do plano: **caminho mínimo e eficiente** — um pipeline sólido e bem documentado vale mais do que múltiplos modelos exploratórios não finalizados. Cada etapa tem um "pronto quando" objetivo para evitar retrabalho.

---

## 2. Estrutura do repositório (criar no dia 1)

```
tech-challenge-fase3/
├── data/
│   ├── raw/            # cópia ou link para a camada Gold da Fase 2
│   └── processed/       # datasets intermediários versionados (ou .gitignore + DVC-lite)
├── notebooks/
│   ├── 01_eda.ipynb
│   ├── 02_feature_engineering.ipynb
│   └── 03_modelagem.ipynb
├── src/
│   ├── preprocessing/    # imputação, encoding, transformação
│   ├── modeling/         # pipelines sklearn, treino, tuning
│   ├── evaluation/        # métricas, validação, SHAP
│   └── visualization/     # gráficos e mapas
├── reports/               # README setorial, decisões analíticas, resultados
├── images/                # figuras exportadas para README/vídeo
├── requirements.txt
├── README.md
└── .gitignore
```

Convenção de branches: `main` (protegida) ← `develop` ← branches de feature (`feat/eda`, `feat/pipeline-preprocessamento`, `feat/modelo-baseline`, `feat/shap`, etc.), integradas via Pull Request com revisão de ao menos 1 colega.

---

## 3. Fases do projeto e cronograma sugerido

Assumindo prazo típico de 3 a 4 semanas corridas; ajustar às datas reais de entrega.

### Fase 0 — Kickoff e setup (dia 1–2)
- Definir papéis da equipe (ver seção 6).
- Criar repositório, estrutura de pastas, `requirements.txt` inicial, `.gitignore`.
- Carregar a camada Gold da Fase 2 e validar que os campos esperados (indicador de alfabetização, metas, dados territoriais, socioeconômicos, populacionais) estão presentes e legíveis.
- **Pronto quando:** todos conseguem rodar `01_eda.ipynb` localmente com os dados carregados.

### Fase 1 — Análise Exploratória (EDA) (dia 2–6)
- Estatísticas descritivas e distribuições da variável-alvo (alfabetizado/não alfabetizado) e das principais features.
- Correlações entre variáveis socioeconômicas/territoriais e o indicador.
- Identificação de missing values, outliers, cardinalidade de categóricas.
- Checagem explícita de candidatos a **data leakage** (variáveis que só existem "depois do fato" ou que vazam o próprio target).
- Formulação de 3–5 hipóteses analíticas (ex.: "renda média municipal correlaciona com taxa de alfabetização", "regiões Norte/Nordeste apresentam maior risco").
- Enriquecimento opcional com fontes externas (IBGE, Censo Escolar, FUNDEB, PNAD, Atlas DH) **somente se agregar poder preditivo claro** — não enriquecer por enriquecer.
- **Pronto quando:** `01_eda.ipynb` documenta padrões, correlações e hipóteses, com decisões de modelagem já esboçadas ao final.

### Fase 2 — Engenharia de atributos e pré-processamento (dia 6–10)
- Definir lista final de features (educacionais, territoriais, socioeconômicas, temporais/populacionais).
- Construir `ColumnTransformer` do sklearn com:
  - Imputação numérica (ex. `SimpleImputer` mediana ou `KNNImputer`).
  - Transformação numérica (padronização/normalização quando necessário).
  - Encoding categórico (`OneHotEncoder`/`OrdinalEncoder` conforme cardinalidade).
- Split treino/validação/teste **antes** de qualquer ajuste de transformadores (evitar leakage), usando `train_test_split` estratificado ou split territorial/temporal se fizer mais sentido para o problema.
- Encapsular todo o pré-processamento dentro de um `Pipeline` sklearn, integrado ao modelo (não como etapa separada em notebook).
- **Pronto quando:** existe uma função/objeto `Pipeline` único, testável, que vai de dados brutos a features prontas para o modelo, sem vazamento.

### Fase 3 — Modelagem supervisionada (dia 10–16)
- Baseline simples (ex. Regressão Logística) para referência.
- 2–3 modelos candidatos (ex. Random Forest, Gradient Boosting/XGBoost/LightGBM) via `Pipeline` completo.
- Validação cruzada estratificada (`StratifiedKFold`) para robustez e generalização.
- Tuning de hiperparâmetros (`GridSearchCV`/`RandomizedSearchCV`) apenas no modelo(s) mais promissor(es) — evitar tunar todos igualmente para poupar tempo.
- Avaliação com métricas adequadas a classificação (accuracy, precision, recall, F1, ROC-AUC) e matriz de confusão — priorizar a métrica mais relevante ao problema (ex. recall para não deixar passar casos de risco).
- **Pronto quando:** um modelo final está selecionado, com métricas registradas em treino/validação/teste e evidência de que não houve overfitting nem leakage.

### Fase 4 — Interpretabilidade (dia 14–17, em paralelo com fim da Fase 3)
- Feature Importance do modelo final.
- SHAP values (summary plot + alguns exemplos individuais) para explicar decisões do modelo.
- Traduzir os achados técnicos em insights de negócio (quais variáveis mais pesam, direção do efeito).
- **Pronto quando:** há gráficos de importância/SHAP salvos em `images/` e interpretados em texto no `reports/`.

### Fase 5 — Aplicação estratégica / perguntas de negócio (dia 16–19)
Responder explicitamente, com apoio dos dados e do modelo:
- Quais fatores mais impactam a alfabetização?
- Quais municípios apresentam maior risco educacional (ex. ranking por probabilidade predita de não-alfabetização)?
- Quais regiões possuem padrões semelhantes (ex. clustering ou análise geográfica simples)?
- Como identificar municípios que podem não atingir metas futuras (aplicar o modelo a cenários/metas)?
- Consolidar em visualizações (mapas, rankings, gráficos) prontas para o README e o vídeo.
- **Pronto quando:** cada pergunta tem uma resposta objetiva, sustentada por um gráfico ou tabela.

### Fase 6 — Documentação e entregáveis finais (dia 19–21)
- Escrever o README completo (ver seção 4).
- Consolidar documentação técnica das decisões analíticas em `reports/`.
- Revisão final do código (limpeza, comentários, `requirements.txt` fechado, pipeline reprodutível de ponta a ponta rodando sem erros em ambiente limpo).
- **Pronto quando:** alguém de fora do grupo consegue clonar o repo, instalar dependências e rodar o pipeline até o resultado final.

### Fase 7 — Vídeo executivo (dia 20–21)
- Roteiro (~5 min): problema educacional → principais insights → valor estratégico → como o modelo apoia políticas públicas.
- Tom de reunião executiva com gestores públicos — foco em decisão, não em detalhes técnicos de código.
- Gravação, edição leve, upload/entrega conforme instruções da disciplina.

---

## 4. Estrutura do README (checklist)

- Contexto do problema
- Objetivo analítico
- Descrição da base utilizada (Gold da Fase 2 + eventuais fontes externas)
- Etapas de modelagem (resumo do pipeline)
- Escolha do algoritmo (e por quê)
- Métricas de avaliação (tabela)
- Interpretação dos resultados (Feature Importance / SHAP)
- Insights encontrados
- Limitações do projeto
- Aplicação prática para políticas públicas
- Possíveis evoluções futuras

---

## 5. Pipeline técnico mínimo obrigatório (checklist de conformidade)

- [ ] Imputação de valores faltantes (numéricas)
- [ ] Transformação de variáveis numéricas e categóricas
- [ ] Tratamento explícito de data leakage (documentado no README/relatório)
- [ ] Pré-processamento integrado ao modelo via `Pipeline` do sklearn
- [ ] Treinamento e validação (cross-validation)
- [ ] Validação garantindo replicabilidade (seed fixa) e generalização (teste hold-out)
- [ ] Feature Importance e/ou SHAP Values

---

## 6. Papéis sugeridos na equipe (ajustar ao tamanho do grupo)

- **EDA & dados**: exploração, hipóteses, tratamento de leakage.
- **Pipeline & modelagem**: pré-processamento sklearn, treino, tuning, validação.
- **Interpretabilidade & aplicação de negócio**: SHAP, feature importance, respostas às perguntas estratégicas, visualizações.
- **Documentação & entrega**: README, organização do repo, PRs, roteiro e edição do vídeo.

Todos participam de EDA inicial e revisão de PRs para garantir entendimento coletivo do projeto.

---

## 7. Riscos e mitigação

| Risco | Mitigação |
|---|---|
| Data leakage não detectado | Checklist explícito na Fase 1/2; revisão cruzada por outro membro da equipe |
| Dados da camada Gold incompletos/inconsistentes | Validar cedo (Fase 0); ter plano B de enriquecimento externo |
| Excesso de tempo tunando múltiplos modelos | Limitar a 2–3 candidatos; tuning só no(s) melhor(es) |
| Falta de tempo para o vídeo | Reservar dias 20–21 exclusivamente para isso; roteiro pronto antes da gravação |
| Pipeline não reprodutível | Testar em ambiente limpo antes da entrega final (Fase 6) |

---

## 8. Critério de "pronto" do projeto

O projeto está pronto para entrega quando: (1) o pipeline roda de ponta a ponta sem erros a partir de dados brutos; (2) o README responde a todos os itens da seção 4; (3) as 5 perguntas de negócio da seção "Aplicação Estratégica" estão respondidas com evidência visual; (4) o vídeo executivo está gravado e dentro do limite de 5 minutos.
