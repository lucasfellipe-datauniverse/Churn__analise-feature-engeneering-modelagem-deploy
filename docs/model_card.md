# Model Card

## Identificacao

| Campo | Conteudo |
|---|---|
| Nome | Modelo de previsao de churn |
| Versao | `[PENDENTE]` |
| Proprietario | `[PENDENTE]` |
| Desenvolvedor | `[PENDENTE]` |
| Validador independente | `[PENDENTE]` |
| Estado | Em desenvolvimento / nao aprovado |
| Data de corte documental | 29/12/2026 |

## Objetivo

Prever a probabilidade de um usuario ficar inativo por mais de 28 dias. O resultado pode apoiar campanhas de retencao ou analises internas.

**Uso permitido:** testes de retencao, segmentacao analitica e priorizacao sob supervisao humana.

**Uso proibido sem aprovacao:** concessao ou negacao de credito, bloqueio de conta, cobranca, preco discriminatorio, analise individual automatizada, decisao automatizada de alta criticidade ou uso fora da finalidade aprovada.

## Definicao do alvo

O projeto considera churn o usuario que nao realiza atividade por mais de 28 dias. No codigo atual, o alvo observado e `flagAtividade`; a definicao operacional completa deve ser validada pela area de negocio.

O score emitido deve ser interpretado como probabilidade ou ranking estimado pelo modelo, nao como garantia da conduta futura do cliente.

## Dados

- Fontes: transacoes, produtos e relacao transacao-produto.
- Unidade estatistica: cliente (`idCliente`) em uma data de referencia (`dtRef`).
- Janela de features: ate a data de referencia.
- O split usa todas as datas, exceto a mais recente; a data mais recente compoe o conjunto OOT.
- Separacao aleatoria: 70% treino e 30% teste no notebook atual.
- Threshold inicial: 0,50.

## Features

As features sao criadas em [feature_engineering.sql](../feature_engineering/feature_engineering.sql). Grupos incluem idade do cliente, recencia, frequencia, horario, tipo de produto, pontos movimentados, tempo assistido, indice relativo de frequencia e intervalos entre atividades.

O notebook define automaticamente as features como todas as colunas da ABT, exceto identificadores e campos finais de acordo com sua posicao. Essa pratica deve ser substituida por uma lista explicita versionada antes da producao.

## Modelos avaliados

- Random Forest
- XGBoost
- LightGBM

O notebook atual utiliza otimizacao OptunaSearchCV e otimiza average precision. Random Forest tem parametros comentados; XGBoost e LightGBM estao ativos.

O melhor modelo final nao esta fixado por este repositorio. A escolha exige o registro da execucao, metricas e aprovacao.

## Metricas

Treino, teste e OOT devem ser registrados para:

- Precisao
- Recall
- F1
- ROC-AUC
- PR-AUC

O calculo esta em [report_metrics_builder.py](../training/report_metrics_builder.py).

## Desempenho

`[PENDENTE] Preencher a partir da versao aprovada. Nao publicar metricas de execucao nao versionadas.`

| Segmento | Precisao | Recall | F1 | ROC-AUC | PR-AUC | Base |
|---|---:|---:|---:|---:|---:|---:|
| Treino | | | | | | |
| Teste | | | | | | |
| OOT | | | | | | |

## Fairness e explicabilidade

- `[PENDENTE]` Selecionar atributos sensiveis permitidos.
- `[PENDENTE]` Analisar impacto em segmentos relevantes.
- `[PENDENTE]` Definir tecnica explicavel para nivel do modelo e da decisao.
- `[PENDENTE]` Registrar SHAP, feature importance ou metodo institucional aprovado.

O repositório não demonstra analise formal de viés ou efeitos desproporcionais.

## Limitacoes

- Base criada para um streaming, nao necessariamente representativa de todos os produtos bancarios.
- Risco de drift por mudanca de comportamento ou de plataformas.
- Possibilidade de vazamento temporal se novas tabelas forem incorporadas.
- O split aleatorio pode misturar observacoes temporais em treino/teste.
- O corte de 0,50 pode nao ser otimo para custos de negocio.
- Falta validacao externa em dados reais e avaliacoes independentes.
- Features derivadas de identificadores ou eventos podem mudar sem controle de schema.

## Monitoramento

Consultar [monitoring.md](monitoring.md). Thresholds atuais nao sao, por si, aprovados para producao.

## Governanca

| Responsabilidade | Nome / cargo | Status |
|---|---|---|
| Proprietario | | `[PENDENTE]` |
| Desenvolvedor | | `[PENDENTE]` |
| Validador independente | | `[PENDENTE]` |
| Dono dos dados | | `[PENDENTE]` |
| Compliance | | `[PENDENTE]` |
| Privacidade/LGPD | | `[PENDENTE]` |
| Seguranca | | `[PENDENTE]` |
| Operacao | | `[PENDENTE]` |
