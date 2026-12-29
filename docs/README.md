# Documentacao do modelo de churn

## Escopo

Este conjunto documenta o modelo de previsao de churn da plataforma de streaming usada neste projeto. Os documentos foram preparados para auditoria interna, validacao independente, privacidade, seguranca, operacao e governanca de modelos em ambiente regulado.

> **Aviso:** este projeto e um case tecnico. O uso em ambiente produtivo do Banco do Nordeste depende de aprovacao formal de Compliance, Juridico, Risco, Seguranca da Informacao, areas de negocio e validacao independente. Os campos marcados como `[PENDENTE]` nao devem ser considerados aprovados.

## Navegacao

| Documento | Objetivo |
|---|---|
| [Arquitetura](arquitetura.md) | Fluxo de dados, componentes e artefatos |
| [Model Card](model_card.md) | Uso previsto, limite, desempenho e responsabilidades |
| [Data Sheet](data_sheet.md) | Origem, qualidade, privacidade e atualizacao dos dados |
| [Dicionario de dados](data_dictionary.md) | Definicao das variaveis e regras de calculo |
| [Validacao do modelo](model_validation.md) | Evidencias, metodo, criterios e aprovacoes |
| [Monitoramento](monitoring.md) | Drift, qualidade, alertas e thresholds |
| [LGPD e privacidade](lgpd_privacy.md) | Finalidade, base legal, dados pessoais e direitos |
| [Compliance regulatorio](compliance_bacen.md) | Matriz de requisitos e controles aplicaveis |
| [Runbook operacional](operational_runbook.md) | Implantacao, operacao, rollback e escalonamento |
| [Resposta a incidentes](incident_response.md) | Contencao, relato, recuperacao e evidencias |
| [Retreinamento e rollback](retraining_and_rollbacks.md) | Gatilhos e processo de mudanca |
| [Registro de riscos](risk_register.md) | Riscos, contingencias e aceite |
| [Registro de aprovacao](approval_record.md) | Controle formal de release e sign-off |

## Estado documental

- Dados tecnicos verificados no repositorio: **documentados**
- Contatos institucionais: **[PENDENTE]**
- Bases legais LGPD: **[PENDENTE - APROVACAO JURIDICA]**
- Normas Bacen aplicaveis: **[PENDENTE - APROVACAO COMPLIANCE]**
- Limites de producao: **[PENDENTE]**
- Criterios de aceite em producao: **[PENDENTE - APROVACAO DE RISCO]**

## Regras de aprovacao

Nenhum modelo deve ser promovido para producao enquanto houver pendencias criticas em seguranca, privacidade, validacao independente, monitoramento ou rollback.
