# Dicionario de dados

## Chaves e referencia

| Campo | Tipo esperado | Definicao | Origem |
|---|---|---|---|
| `dtRef` | Date | Data de referencia da feature | Gerado pelo pipeline |
| `idCliente` | String/ID | Identificador do cliente | Sistema origem |
| `dtCriacao` | Timestamp | Data da transacao | Tabela Silver |
| `idTransacao` | String/ID | Identificador da transacao | Tabela Silver |
| `idTransacaoProduto` | String/ID | Identificador da relacao transacao-produto | Tabela Silver |
| `idProduto` | String/ID | Identificador do produto | Tabela Silver |
| `descNomeProduto` | String | Nome do produto | Tabela Silver |
| `vlPontosTransacao` | Decimal/Numeric | Valor positivo ou negativo de pontos | Tabela Silver |
| `flagAtividade` | Integer 0/1 | Alvo do modelo | `[PENDENTE: definicao/geracao formal]` |

## Perfil e recencia

| Campo | Definicao |
|---|---|
| `qtdIdadeDias` | Maior diferença em dias entre `dtRef` e `dtCriacao` |
| `QtdDiasUltTransacao` | Menor diferença em dias entre `dtRef` e `dtCriacao` |
| `qtdTransacoes` | Quantidade distinta de transacoes |
| `qtdTransacoesDia` | Transacoes distintas por dias distintos com transacao |
| `qtdPontosDia` | Valor absoluto de pontos dividido pelos dias distintos |
| `qtdInterval28days` | Quantidade de intervalos entre dias ativos maiores que 28 |

## Frequencia por dia da semana

`pctDia01` a `pctDia07` representam a proporcao de transacoes distintas em cada dia da semana em relação ao total de transacoes do cliente.

## Frequencia por periodo do dia

| Campo | Janela |
|---|---|
| `pctManha` | 06h00-11h59 |
| `pctTarde` | 12h00-17h59 |
| `pctNoite` | 18h00-23h59 |
| `pctMadrugada` | 00h00-05h59 |

## Uso de produto

Campos `pct*` representam proporcao de ocorrencias de cada produto em relação ao total de relacoes transacao-produto.

Produtos identificados no SQL:

- ChatMessage
- Lista de presença
- Resgatar Ponei
- Presença Streak
- Troca de Pontos StreamElements

## Janelas móveis

As features `D7`, `D14`, `D28` e `D56` representam periodos terminados em `dtRef`:

- D7: ultimos 7 dias
- D14: ultimos 14 dias
- D28: ultimos 28 dias
- D56: ultimos 56 dias

Exemplos:

| Campo | Definicao |
|---|---|
| `qtdTransacaoDiaD7` | Transacoes por dia ativo nos ultimos 7 dias |
| `vlPontosPosD28` | Soma de pontos positivos nos ultimos 28 dias |
| `vlPontosNegD56` | Soma de pontos negativos nos ultimos 56 dias |
| `qtdPontosDiaD14` | Valor absoluto de pontos por dia ativo em 14 dias |

## Tempo assistido

| Campo | Definicao |
|---|---|
| `qtMinutosAssistidos` | Soma dos minutos por dia |
| `qtMinutosAssistidoD7` | Soma em 7 dias |
| `qtMinutosAssistidosD14` | Soma em 14 dias |
| `qtMinutosAssistidosD28` | Soma em 28 dias |
| `qtMinutosAssistidosD56` | Soma em 56 dias |
| `avgMinutosAssistidos` | Média de minutos por dia |
| `avgMinutosAssistidoD7` | Média em 7 dias |
| `avgMinutosAssistidosD14` | Média em 14 dias |
| `avgMinutosAssistidosD28` | Média em 28 dias |
| `avgMinutosAssistidosD56` | Média em 56 dias |

## Indicadores de momentum

| Campo | Definicao |
|---|---|
| `vlIFRBruto` | IFR bruto calculado sobre diferenças de transacoes diarias |
| `vlIFRPlus1` | IFR com ajuste de 1 |
| `vlIFRPlus1Case` | Variante com tratamento quando perdas valem zero |
| `vlGanhoLiquido` | Soma das diferenças positivas e negativas |
| `avgIntervalDays` | Média dos intervalos entre dias ativos |
| `medianIntervalDays` | Mediana dos intervalos |
| `maxIntervalDays` | Maior intervalo |
| `stdIntervalDays` | Desvio padrão dos intervalos |

## Campos de saída

| Campo | Definicao |
|---|---|
| `ChurnScore_0` | Probabilidade da classe 0 |
| `ChurnScore_1` | Probabilidade da classe 1 / probabilidade de churn |
