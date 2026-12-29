# Arquitetura da solucao

## Visao geral

```text
Fontes transacionais
        |
        v
Databricks / tabela Silver
        |
        v
feature_engineering.sql
        |
        v
ABT / churn_tables.gold.abt_points_churn
        |
        v
Treinamento, validacao e MLflow
        |
        v
Alias de producao no Model Registry
        |
        v
Feature Store churn_tables.gold.feature_store
        |
        v
Previsao e churn_tables.gold.churn_score
```

## Componentes

| Componente | Implementacao atual |
|---|---|
| Ingestao/ETL | [ETL.ipynb](../ETL/ETL.ipynb) |
| Eng. de features | [feature_engineering.sql](../feature_engineering/feature_engineering.sql) |
| Feature Store | [ingestao_feature_store.ipynb](../feature_engineering/ingestao_feature_store.ipynb) |
| Exploracao | [exploratoria.ipynb](../training/exploratoria.ipynb) |
| Treinamento | [train.ipynb](../training/train.ipynb) |
| Fabrica de modelos | [model_builder.py](../training/model_builder.py) |
| Metricas | [report_metrics_builder.py](../training/report_metrics_builder.py) |
| Predicao | [predict.ipynb](../training/predict.ipynb) |

## Artefatos e tabelas

| Artefato | Finalidade | Banco/esquema |
|---|---|---|
| Transacoes | Dados transacionais historicos | `churn_tables.silver.transacoes` |
| Produtos | Catalogo de produtos | `churn_tables.silver.produtos` |
| Relacao transacao-produto | Vinculo entre transacao e produto | `churn_tables.silver.transacao_produto` |
| ABT | Dados de treino e validacao | `churn_tables.gold.abt_points_churn` |
| Feature Store | Features para inferencia | `churn_tables.gold.feature_store` |
| Scores | Resultado do modelo | `churn_tables.gold.churn_score` |

## Codigo de data

- Todas as features historicas são calculadas ate `date('{date}')`.
- O treino considera a data mais recente como OOT.
- A rpedição usa o modelo registrado em `models:/churn_models.models.model_churn@production`.
- Os resultados incluem `dtRef`, `idCliente`, `ChurnScore_0` e `ChurnScore_1`.

## Controles exigidos antes de producao

- [PENDENTE] Catalogo de dados e classificacao de criticidade.
- [PENDENTE] Permissoes por usuario, grupo e job.
- [PENDENTE] Segredos fora do notebook e em cofre aprovado.
- [PENDENTE] Lock de dependencias e runtime.
- [PENDENTE] Pipeline CI/CD com testes automatizados.
- [PENDENTE] Regressao de schema e compatibilidade.
- [PENDENTE] Linhagem tecnica no Unity Catalog ou ferramenta institucional.
