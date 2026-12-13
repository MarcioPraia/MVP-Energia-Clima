# El Niño, La Niña e continuidade do fornecimento de energia elétrica no Brasil

**MVP de Análise de Dados e Boas Práticas** · v1.0.0 · 13/12/2026

[Executar no Google Colab](https://colab.research.google.com/github/MarcioPraia/MVP-Energia-Clima/blob/v1.0.0/MVP_Energia_Clima.ipynb) · [Ler o notebook com resultados](MVP_Energia_Clima.ipynb) · [Histórico de versões](CHANGELOG.md)

**Quanto da diferença entre meses de El Niño e meses neutros permanece quando levamos em conta a época do ano?** Nas 66 empresas com séries completas, a diferença média mensal de duração das interrupções caiu de **11,7 para 2,2 minutos** após o ajuste sazonal.

| Recorte | Resultado | Onde conferir |
|---|---|---|
| 192 meses, de 2010 a 2025 | O FEC passou de +0,0436 para −0,0490 interrupção por unidade na comparação de El Niño com a fase neutra após o ajuste. | Figura 2 |
| Sazonalidade | Janeiro teve cerca de 41 minutos de DEC a mais que junho, em média. | Figura 6 |
| Intensidade do ONI | As correlações com os desvios de DEC e FEC foram 0,0873 e −0,0344. | Figura 7 |
| Light em meses de El Niño | O DEC ficou 8,5 minutos abaixo da média de Enel RJ, EDP SP e EDP ES e 5,7 minutos acima da média das duas EDPs. | Figura 9 |

A análise descreve associações. A fase climática não mede as condições meteorológicas locais. Os indicadores de cada empresa são medianas dos conjuntos, sem ponderação pelo número de consumidores.

## Como executar

1. Abra o notebook pelo link do Colab e selecione um ambiente Python.
2. Execute todas as células em ordem. O notebook baixa o [painel compactado](https://raw.githubusercontent.com/MarcioPraia/MVP-Energia-Clima/d171374b65f1c4b0dfa7ed505e4263159e82279e/dados/continuidade_clima.csv.gz) de um commit fixo e verifica o SHA-256 antes da leitura.
3. Confira as nove figuras e as respostas na seção 6. Para verificar a preparação dos dados, consulte a seção 3 deste README.

Para reproduzir o ambiente local, use Python 3.12, instale as [dependências](requirements.txt) com `python -m pip install -r requirements.txt` e selecione o kernel no VS Code ou Jupyter. É necessário acesso ao GitHub durante a carga.

## 1. Problema e perguntas

### 1.1 Contexto e objetivo

Trabalho na Light e acompanhei a ampliação significativa da capacidade de atendimento emergencial na preparação para o El Niño de 2026/2027. As equipes contratadas já estão em campo. Essa experiência motivou o estudo sobre quando manter o reforço, mobilizá-lo novamente ou realocar equipes. A análise histórica termina em 2025 e não avalia a eficácia dessa contratação.

Uma distribuidora pode registrar interrupções mais longas sem que elas se tornem mais frequentes. Para orientar investigações sobre contingência e restabelecimento, vamos examinar separadamente a duração (DEC) e a frequência (FEC) das interrupções. O objetivo é verificar se esses indicadores variam entre fases climáticas quando comparamos os mesmos meses do calendário.

O recorte vai de janeiro de 2010 a dezembro de 2025. Cada observação corresponde a um conjunto de unidades consumidoras de uma distribuidora em um mês. A comparação entre empresas usa a mediana mensal dos conjuntos, com peso igual por conjunto. Ela descreve o conjunto típico e não representa o indicador regulatório da distribuidora nem a experiência do consumidor médio.

### 1.2 Perguntas ou hipóteses

- **H1** — Em meses de El Niño, quanto o DEC difere do observado em meses neutros da mesma época do ano?
- **H2** — Como o FEC varia entre El Niño, La Niña e neutralidade?
- **H3** — A direção e a magnitude dessas diferenças variam entre os grupos regionais das 12 empresas identificadas?
- **H4** — Como as diferenças observadas na Light se comparam às dos três pares selecionados no Sudeste nos mesmos meses?

O índice climático é comum a todo o país. Milhares de conjuntos observados no mesmo mês não representam milhares de episódios climáticos independentes. A análise descritiva não identifica causas nem mede chuvas locais. Mudanças na rede, na composição dos conjuntos e nas regras de apuração podem afetar as comparações.

## 2. Fonte e significado dos dados

### 2.1 Proveniência e acesso

**ANEEL** — [Indicadores coletivos de continuidade](https://dadosabertos.aneel.gov.br/pt_BR/dataset/indicadores-coletivos-de-continuidade-dec-e-fec), arquivos de 2010–2019 e 2020–2029, domínio dos indicadores e [dicionário de continuidade, versão 1.0](https://dadosabertos.aneel.gov.br/dataset/d5f0712e-62f6-4736-8dff-9991f10758a7/resource/5d91171a-eb4e-4f66-8418-2833567123ae/download/dm-indicadores-continuidade.pdf). Licença ODbL. Ao distribuir a base derivada, manter o crédito, a indicação das alterações e a licença ODbL. Extrair apenas DEC e FEC mensais apurados, excluindo limites, parcelas e períodos agregados. O intervalo dos arquivos não garante cobertura de todas as empresas em todos os meses.

**NOAA/CPC** — [ONI histórico, ERSSTv6](https://www.cpc.ncep.noaa.gov/products/analysis_monitoring/enso/oni/v6/), consultado em 13/12/2026. O [CSV local](dados/oni_v6.csv) reorganiza a tabela por mês central, de janeiro de 2009 a outubro de 2026. As margens permitem identificar episódios que atravessam os limites do estudo. Atribuir a série à NOAA/CPC e identificar esta conversão. O ONI foi escolhido para análise histórica. O monitoramento oficial atual usa o RONI.

**Geografia** — O dicionário de continuidade não contém UF. Usamos a região de 12 empresas de grande porte com siglas coincidentes no [ranking ANEEL de 2025](https://www.gov.br/aneel/pt-br/centrais-de-conteudos/relatorios-e-indicadores/distribuicao/ranking-de-continuidade/2025). A localização histórica dos conjuntos continua em aberto.

### 2.2 Dicionário das variáveis

| Campo | Significado | Tipo e unidade | Tratamento previsto |
|---|---|---|---|
| DatGeracaoConjuntoDados | Geração do arquivo ANEEL | Data | Controle da versão |
| SigAgente | Sigla da distribuidora | Categoria | Conferir mudanças de nome |
| NumCNPJ | Identificação do agente | Texto, 14 dígitos | Preservar zeros iniciais |
| IdeConjUndConsumidoras | Identificação do conjunto | Texto | Combinar com agente e período |
| DscConjUndConsumidoras | Nome do conjunto | Texto | Conferência de cadastro |
| SigIndicador | Indicador informado | Categoria | Validar códigos no domínio |
| AnoIndice | Ano de referência | Inteiro | 2010 a 2025 |
| NumPeriodoIndice | Mês de referência | Inteiro | 1 a 12 |
| VlrIndiceEnviado | Valor informado | Decimal | Separar conforme indicador |
| competencia | Mês comum às fontes | AAAA-MM | DJF corresponde a janeiro, JFM a fevereiro e assim por diante |
| oni_c | Anomalia trimestral móvel da temperatura superficial do mar na região Niño 3.4 | Decimal, °C | Um valor por mês central |
| fase | Classificação histórica derivada do ONI | Categoria | El Niño, La Niña ou neutra |
| dec_h | Duração equivalente por unidade consumidora | Horas decimais | Derivada do DEC apurado |
| fec | Frequência equivalente por unidade consumidora | Interrupções por unidade | Derivada do FEC apurado |
| regiao | Região do agente em 2025 | Categoria, cinco regiões brasileiras | Somente no recorte exploratório do notebook |
| dec_h_ref | Mediana do DEC nos meses neutros da mesma empresa e mês do calendário | Real, horas | Referência sazonal |
| fec_ref | Mediana do FEC nos meses neutros da mesma empresa e mês do calendário | Real, interrupções por unidade | Referência sazonal |
| dec_h_desvio | dec_h menos dec_h_ref | Real, horas | Exige DEC e referência válidos |
| fec_desvio | fec menos fec_ref | Real, interrupções por unidade | Exige FEC e referência válidos |

Ausência de medição não significa zero. Manter valores ausentes e informar a cobertura para cada indicador. Investigar chaves repetidas antes de converter os indicadores em colunas. Identificadores não entram em médias ou correlações.

### Critérios de comparação

1. Classificamos os episódios com pelo menos cinco trimestres móveis consecutivos de ONI ≥ +0,5 °C ou ≤ −0,5 °C. Aplicamos a regra antes do recorte temporal.
2. Vinculamos o ONI a cada competência e calculamos a mediana dos conjuntos para cada empresa e mês. Das 67 empresas com registros nos 192 meses, 66 tinham ambos os indicadores em todos os meses.
3. Para cada empresa e mês do calendário, subtraímos a mediana das observações neutras correspondentes. Comparamos a média dos desvios de cada fase com a média dos desvios neutros. Repetimos a comparação com os valores sem ajuste na Figura 2.
4. Na Figura 9, comparamos a Light com a média dos outros três agentes na mesma fase, atribuindo peso igual a cada empresa. Essa comparação usa os valores sem ajuste.

## 3. Integração e cobertura

O [painel mensal](dados/continuidade_clima.csv.gz) contém 596.974 linhas únicas por competência, CNPJ e conjunto. O [relatório de cobertura](dados/cobertura.csv) contabiliza meses com ao menos um registro por combinação de CNPJ e sigla. Das 115 combinações, 67 aparecem nos 192 meses. Isso não garante que todos os conjuntos permaneçam os mesmos. A LIGHT SESA tem 19.956 linhas nos 192 meses, todas com DEC e FEC.

O [domínio da ANEEL](dados/dominio-indicadores.csv) identifica os totais de três minutos pelas siglas exatas DEC e FEC. Dos 1.979.994 registros selecionados, 786.177 repetiam a mesma chave, indicador e valor. Mantivemos uma ocorrência por medição. Não houve valores divergentes na mesma chave. A transformação em duas colunas preservou 1 ausência de DEC e 130 de FEC. Não houve valores negativos. A releitura confirmou a ordenação e unicidade das chaves e a correspondência de todas as linhas com o ONI. São 51 meses de El Niño, 50 de La Niña e 91 neutros.

### Reprodução

Para usar o painel, basta o CSV compactado em UTF-8, com separador vírgula e ponto decimal. Ler `cnpj` e `conjunto` como texto. Esses campos correspondem a NumCNPJ e IdeConjUndConsumidoras. A coluna `agente` contém SigAgente sem espaços externos.

Para reconstruir o painel, baixar [2010–2019](https://dadosabertos.aneel.gov.br/dataset/d5f0712e-62f6-4736-8dff-9991f10758a7/resource/b4dbdc46-a8a3-4e5d-9565-9f23b1156496/download/indicadores-continuidade-coletivos-2010-2019.zip) e [2020–2029](https://dadosabertos.aneel.gov.br/dataset/d5f0712e-62f6-4736-8dff-9991f10758a7/resource/4493985c-baea-429c-9df5-3030422c71d7/download/indicadores-continuidade-coletivos-2020-2029.zip) para uma pasta chamada `originais`. Executar `python integrar.py originais` na raiz do projeto com Python 3.12, sem pacotes adicionais. O script verifica o SHA-256 dos ZIPs baixados em 13/12/2026. A ANEEL atualiza os arquivos e uma revisão diferente exige nova conferência. Para verificar somente a cópia entregue e regenerar a cobertura, usar `python -c "import integrar; integrar.conferir()"`.

Base derivada disponibilizada sob [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/), com dados da ANEEL e índice histórico NOAA/CPC.
