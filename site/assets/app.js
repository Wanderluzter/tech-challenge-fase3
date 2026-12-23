// Diagrama do pipeline, plano e perguntas de negócio (conteúdo de src/ e docs/plano_execucao.md).
(function () {
  const etapas = [
    { t: 'Camada Gold', s: 'Tech Challenge 2', d: '<p>Indicador Criança Alfabetizada, metas nacionais, estaduais e municipais e dados territoriais vindos da pipeline do Tech Challenge 2. Fontes externas (IBGE, Censo Escolar, FUNDEB, PNAD, Atlas do Desenvolvimento Humano) só entram se agregarem poder preditivo claro.</p>' },
    { t: 'Split', s: 'antes de qualquer fit', d: '<p><code>train_test_split</code> estratificado com semente fixa (42), feito antes de ajustar qualquer transformador. Split territorial ou temporal fica como opção se fizer mais sentido para o problema.</p>' },
    { t: 'Numéricas', s: 'mediana + padronização', d: '<p><code>SimpleImputer(strategy="median")</code> seguido de <code>StandardScaler</code>, dentro de um <code>ColumnTransformer</code>.</p>' },
    { t: 'Categóricas', s: 'moda + one-hot', d: '<p><code>SimpleImputer(strategy="most_frequent")</code> seguido de <code>OneHotEncoder(handle_unknown="ignore")</code>, por exemplo para UF e rede de ensino.</p>' },
    { t: 'Modelos', s: 'baseline e candidatos', d: '<p>Baseline de regressão logística para referência e Random Forest como candidato principal, com Gradient Boosting, XGBoost ou LightGBM na comparação. Tuning só no mais promissor.</p>' },
    { t: 'Validação', s: 'StratifiedKFold (5)', d: '<p>Validação cruzada estratificada com accuracy, precisão, recall, F1 e ROC-AUC, guardando também o score de treino para ver overfitting. Depois, uma avaliação única no teste separado.</p>' },
    { t: 'Interpretação', s: 'importância e SHAP', d: '<p>Importância das variáveis do modelo final e SHAP (summary plot e exemplos individuais), traduzidos em quais fatores mais pesam e em que direção.</p>' },
  ];
  const flow = document.getElementById('flow');
  const detail = document.getElementById('flow-detail');
  etapas.forEach((e, i) => {
    if (i > 0) {
      const a = document.createElement('span');
      a.className = 'arrow';
      a.textContent = '→';
      a.setAttribute('aria-hidden', 'true');
      flow.appendChild(a);
    }
    const b = document.createElement('button');
    b.type = 'button';
    b.className = 'node';
    b.innerHTML = `<div class="t">${e.t}</div><div class="s">${e.s}</div>`;
    b.addEventListener('click', () => select(i));
    flow.appendChild(b);
  });
  function select(i) {
    flow.querySelectorAll('.node').forEach((n, j) => n.setAttribute('aria-pressed', j === i ? 'true' : 'false'));
    detail.innerHTML = `<h3>${etapas[i].t}</h3>${etapas[i].d}`;
  }
  select(0);

  const fases = [
    ['Kickoff e setup', 'estrutura do repositório, dependências e carga da Gold'],
    ['Análise exploratória', 'distribuições, correlações, valores faltantes e hipóteses'],
    ['Engenharia de atributos', 'lista final de features e o Pipeline sem vazamento'],
    ['Modelagem', 'baseline, candidatos, validação cruzada e tuning'],
    ['Interpretabilidade', 'importância das variáveis e SHAP'],
    ['Aplicação estratégica', 'respostas às perguntas de negócio com gráficos'],
    ['Documentação e vídeo', 'README completo e vídeo executivo de até 5 minutos'],
  ];
  document.getElementById('fases').innerHTML = fases.map(([t, d], i) => `<li><b>${i}. ${t}:</b> ${d}</li>`).join('');

  const checklist = [
    'Imputação de valores faltantes',
    'Transformação de variáveis numéricas e categóricas',
    'Tratamento explícito de data leakage',
    'Pré-processamento integrado ao modelo via Pipeline',
    'Treino e validação cruzada',
    'Semente fixa e teste hold-out',
    'Feature Importance e SHAP',
  ];
  document.getElementById('checklist').innerHTML = checklist.map((t) => `<li><span class="badge" style="margin-right:8px">a fazer</span>${t}</li>`).join('');

  const perguntas = [
    ['Quais fatores mais impactam a alfabetização?', 'Importância das variáveis e SHAP do modelo final.'],
    ['Quais municípios têm maior risco educacional?', 'Ranking pela probabilidade prevista de não alfabetização.'],
    ['Quais regiões têm padrões parecidos?', 'Agrupamento ou análise geográfica simples.'],
    ['Quem pode não atingir as metas futuras?', 'O modelo aplicado aos cenários de meta até 2030.'],
  ];
  document.getElementById('lista-perguntas').innerHTML = perguntas
    .map(([q, a]) => `<div class="card"><h3>${q}</h3><p>${a}</p></div>`)
    .join('');
})();
