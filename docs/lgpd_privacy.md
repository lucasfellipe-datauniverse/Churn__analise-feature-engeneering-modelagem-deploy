# LGPD e privacidade

## Status

Documento tecnico em andamento. A base legal, finalidade e fluxos reais dependem de aprovacao formal do Encarregado de Dados, Juridico e Compliance.

## Dados envolvidos

O repositorio contem ou pode acessar:

- Identificador do cliente
- Transacoes
- Produtos utilizados
- Horarios e frequencias
- Tempo de uso
- Pontos movimentados
- Indicadores derivados

Os dados devem ser classificados conforme a politica institucional.

## Finalidade

Finalidade técnica declarada:

- Analisar probabilidade de churn em plataforma de streaming
- Auxiliar campanhas de retencao

Qualquer novo uso exige avaliacao de compatibilidade e aprovacao.

## Base legal

`[PENDENTE - APROVACAO JURIDICA]`

Registrar uma das bases permitidas aplicável ao contexto, como:

- Execucao de contrato
- Obrigacao legal
- Legítimo interesse com balanceamento
- Consentimento
- Outra base legal aplicavel

Nao presumir consentimento.

## Minimização

- Reavaliar a necessidade de todas as features.
- Evitar dados diretamente identificaveis em logs.
- Avaliar pseudonimizacao de `idCliente`.
- Utilizar agregacoes e variaveis necessarias.
- Bloquear campos sensiveis sem caso de uso aprovado.

## Avaliacao de impacto

Executar RIPD/DPIA ou processo institucional equivalente antes de producao quando houver risco relevante.

Itens a preencher:

- Riscos aos titulares
- Medidas mitigadoras
- Encarregado
- Dados tratados
- Destinatarios
- Retencao
- Transferencia
- Resultado da avaliacao

## Direitos dos titulares

Definir processo para:

- Confirmacao de tratamento
- Acesso
- Correcao
- Oposicao
- Eliminacao, quando aplicável
- Reconsideracao humana
- Informacao sobre uso e logica

O canal institucional deve ser registrado.

## Controles

| Controle | Implementacao |
|---|---|
| Criptografia | [PENDENTE] |
| Mascaramento | [PENDENTE] |
| Separacao de acessos | [PENDENTE] |
| Auditoria | [PENDENTE] |
| Retencao | [PENDENTE] |
| Descarte seguro | [PENDENTE] |
| Logs sem dados sensiveis | [PENDENTE] |
| Transferencia internacional | [PENDENTE] |

## Decisao automatizada

Se o modelo passar a influenciar direitos ou interesses relevantes, a conformidade deve incluir:

- Aviso adequado
- Fundamentacao
- Revisao humana
- Criterio de contestacao
- Registro da decisao

## Incidente

Em vazamento ou acesso indevido:

1. Conter.
2. Preservar evidencias.
3. Comunicar Seguranca e Privacidade.
4. Avaliar notificacao e prazo.
5. Registrar impacto e titulares.

Consultar [incident_response.md](incident_response.md).
