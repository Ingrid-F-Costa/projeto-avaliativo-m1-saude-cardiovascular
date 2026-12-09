# Projeto Avaliativo M1: Limpeza de dados de saúde cardiovascular

Pipeline em Python, orientado a objetos, para limpeza e preparação de uma base de indicadores de saúde cardiovascular (BRFSS 2015), com divisão em treino e teste. Projeto avaliativo final do Módulo 01 do curso Desenvolvimento de IA para Análise Preditiva (Turma 05).

## Problema e objetivo

Dados de saúde costumam chegar com registros repetidos, códigos inválidos e valores ausentes. Se esses problemas não forem tratados, qualquer análise ou modelo preditivo construído em cima deles fica comprometido. O objetivo deste projeto é construir um pipeline reproduzível que leia a base bruta, valide a estrutura, aplique regras de limpeza justificadas, divida os dados em treino (80%) e teste (20%) sem vazamento de informação e gere os arquivos finais, os logs e os gráficos de inspeção. A variável alvo é `HeartDiseaseorAttack` (doença cardíaca ou infarto).

## Origem dos dados

A base é uma cópia didática do BRFSS 2015 (Behavioral Risk Factor Surveillance System, CDC), disponibilizada pelo curso. Possui 254.880 linhas e 23 colunas. Fonte original: https://www.cdc.gov/brfss/

Arquivo usado: `dados/brutos/dataset_indicadores_cardiovasculares.csv`.

## Estrutura do projeto

```
projeto-avaliativo-m1-saude-cardiovascular/
├── main.py                      ponto de entrada
├── requirements.txt             dependências com versões fixas
├── pipeline_limpeza/            pacote com as classes
│   ├── configuracao.py          constantes, regras do dicionário e log
│   ├── leitor.py                LeitorDados
│   ├── validador.py             ValidadorDados
│   ├── graficos.py              GeradorGraficos
│   ├── limpador.py              LimpadorDados
│   ├── divisor.py               DivisorTreinoTeste
│   ├── exportador.py            ExportadorDados
│   └── pipeline.py              PipelineLimpeza (orquestra tudo)
├── dados/
│   ├── brutos/                  base original
│   └── processados/             treino_limpo.csv e teste_limpo.csv
├── saidas/                      gráficos gerados
├── logs/                        pipeline.log
└── docs/
    └── decisoes_limpeza.md      justificativas da limpeza
```

## Como executar

Versão do Python usada: 3.15.3.

1. Clone o repositório e entre na pasta:

```
git clone https://github.com/Ingrid-F-Costa/projeto-avaliativo-m1-saude-cardiovascular.git
cd projeto-avaliativo-m1-saude-cardiovascular
```

2. Crie e ative o ambiente virtual (Windows PowerShell):

```
python -m venv .venv
.venv\Scripts\Activate.ps1
```

3. Instale as dependências:

```
pip install -r requirements.txt
```

4. Execute o pipeline:

```
python main.py
```

## Arquivos gerados

- `dados/processados/treino_limpo.csv` e `dados/processados/teste_limpo.csv`: bases finais, com 202.944 e 50.736 linhas.
- `saidas/grafico_alvo.png`, `saidas/grafico_bmi.png` e `saidas/grafico_idade.png`: gráficos de inspeção.
- `logs/pipeline.log`: registro de cada etapa, com contagens antes e depois.

## Resumo das decisões

A ordem das etapas foi pensada para evitar vazamento de dados: remoção de cópias exatas e marcação de códigos inválidos (regras fixas do dicionário) antes da divisão, e cálculo de medianas e modas apenas no treino, aplicadas depois ao treino e ao teste. A divisão é estratificada pela variável alvo, com semente fixa 42. O detalhamento de cada decisão, com problema, ação, justificativa, impacto e alternativa considerada, está em [docs/decisoes_limpeza.md](docs/decisoes_limpeza.md).

## Limitações

- Os preenchimentos usam mediana e moda globais, sem considerar subgrupos (por exemplo, por faixa etária).
- A faixa de plausibilidade do BMI (12 a 98) é um critério de limpeza e não um critério clínico.
- A coluna `soma_dias_saude_nao_boa` não representa dias únicos, pois os dias podem coincidir entre saúde mental e física.
- A base é uma cópia didática e não deve ser usada para conclusões clínicas.

## Melhorias futuras

- Testes automatizados para cada classe.
- Preenchimento por subgrupos ou por métodos mais sofisticados.
- Tratamento do desbalanceamento do alvo na etapa de modelagem.
- Execução do pipeline por linha de comando, com parâmetros.

## Uso de inteligência artificial

Foi usado o Claude (Anthropic) como apoio durante o projeto: para orientar o passo a passo de Git e GitHub e estruturar as classes do pipeline. O código foi executado e testado por mim, os resultados foram conferidos nos logs e nos gráficos gerados, e os textos foram revisados e adaptados por mim. As decisões de limpeza foram discutidas e compreendidas por mim antes de serem registradas.

## Material de apoio reutilizado

Conceitos de orientação a objetos, estrutura de pacote e fluxo de Git (branches e pull requests) seguem o material de aula do curso. Nenhum trecho de código externo foi copiado sem indicação.

## Vídeo de apresentação

Link: [COLE AQUI O LINK DO GOOGLE DRIVE QUANDO GRAVAR O VÍDEO]

## Autora

Ingrid F. Costa
