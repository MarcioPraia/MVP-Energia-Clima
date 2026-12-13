# El Niño, La Niña e continuidade do fornecimento de energia elétrica no Brasil

MVP de Análise de Dados e Boas Práticas · v0.6.0 · 13/12/2026

Na seção 5.7, comparamos Light, Enel RJ, EDP SP e EDP ES nos mesmos 192 meses. Durante El Niño, o DEC mensal da Light ficou 8,5 minutos abaixo da média dos três pares e 5,7 minutos acima da média das duas EDPs. A escolha dos pares muda a conclusão. Usamos medianas dos conjuntos, sem ponderação por consumidores.

Na seção 5.6, os gráficos mostram a evolução mensal do ONI, do DEC e do FEC. No painel de 66 empresas, janeiro superou junho em cerca de 41 minutos de DEC, em média. As correlações contemporâneas entre o ONI e os desvios sazonais foram fracas (DEC 0,0873 e FEC −0,0344). A tendência de queda dos indicadores ainda requer análise separada.

## Como executar

[Abrir no Google Colab](https://colab.research.google.com/github/MarcioPraia/MVP-Energia-Clima/blob/main/MVP_Energia_Clima.ipynb) ou consultar o [notebook executado](MVP_Energia_Clima.ipynb). Execute todas as células em ordem. O notebook baixa o painel de uma revisão fixa deste repositório e verifica seu SHA-256. Para reproduzir o ambiente local, use Python 3.12 e `python -m pip install -r requirements.txt`.

Em 66 empresas com os dois indicadores nos 192 meses, a diferença de DEC entre El Niño e neutralidade passou de +11,7 para +2,2 minutos após ajuste pelo mês do calendário. A associação é descritiva.

## 1. Problema e perguntas

### 1.1 Contexto e objetivo

Uma distribuidora pode registrar interrupções mais longas sem que elas se tornem mais frequentes. Para orientar investigações sobre contingência e restabelecimento, vamos examinar separadamente a duração (DEC) e a frequência (FEC) das interrupções. O objetivo é verificar se esses indicadores variam entre fases climáticas quando comparamos os mesmos meses do calendário.

O recorte proposto vai de janeiro de 2010 a dezembro de 2025. Cada observação corresponde a um conjunto de unidades consumidoras de uma distribuidora em um mês. A comparação entre empresas usará a mediana mensal dos conjuntos, com peso igual por conjunto. Ela descreve o conjunto típico e não representa o indicador regulatório da distribuidora nem a experiência do consumidor médio.

### 1.2 Perguntas ou hipóteses

- **H1** — Em meses de El Niño, quanto o DEC difere do observado em meses neutros da mesma época do ano?
- **H2** — Como o FEC varia entre El Niño, La Niña e neutralidade?
- **H3** — A direção e a magnitude dessas diferenças variam entre regiões do Brasil?
- **H4** — Como as diferenças observadas na Light se comparam às das demais distribuidoras do Sudeste nos mesmos meses?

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

Ausência de medição não significa zero. Manter valores ausentes e informar a cobertura para cada indicador. Investigar chaves repetidas antes de converter os indicadores em colunas. Identificadores não entram em médias ou correlações.

### Critérios de comparação

1. Classificar como El Niño as sequências de pelo menos cinco trimestres móveis consecutivos com ONI ≥ +0,5 °C e como La Niña as sequências com ONI ≤ −0,5 °C. Classificar os demais períodos observados como neutros para este estudo. Aplicar a regra antes de recortar os 192 meses.
2. Cruzar pela competência, exigindo uma única linha climática por mês. Verificar contagens antes e depois e listar meses sem correspondência.
3. Comparar as medianas brutas por fase com as diferenças em relação à mediana dos meses neutros do mesmo mês do calendário e da mesma distribuidora. Sem referência neutra, registrar a comparação como indisponível. Para H4, excluir a Light do grupo de referência e dar o mesmo peso a cada outra empresa.

## 3. Integração e cobertura

O [painel mensal](dados/continuidade_clima.csv.gz) contém 596.974 linhas únicas por competência, CNPJ e conjunto. O [relatório de cobertura](dados/cobertura.csv) contabiliza meses com ao menos um registro por combinação de CNPJ e sigla. Das 115 combinações, 67 aparecem nos 192 meses. Isso não garante que todos os conjuntos permaneçam os mesmos. A LIGHT SESA tem 19.956 linhas nos 192 meses, todas com DEC e FEC.

O [domínio da ANEEL](dados/dominio-indicadores.csv) identifica os totais de três minutos pelas siglas exatas DEC e FEC. Dos 1.979.994 registros selecionados, 786.177 repetiam a mesma chave, indicador e valor. Mantivemos uma ocorrência por medição. Não houve valores divergentes na mesma chave. A transformação em duas colunas preservou 1 ausência de DEC e 130 de FEC. Não houve valores negativos. A releitura confirmou a ordenação e unicidade das chaves e a correspondência de todas as linhas com o ONI. São 51 meses de El Niño, 50 de La Niña e 91 neutros.

### Reprodução

Para usar o painel, basta o CSV compactado em UTF-8, com separador vírgula e ponto decimal. Ler `cnpj` e `conjunto` como texto. Esses campos correspondem a NumCNPJ e IdeConjUndConsumidoras. A coluna `agente` contém SigAgente sem espaços externos.

Para reconstruir o painel, baixar [2010–2019](https://dadosabertos.aneel.gov.br/dataset/d5f0712e-62f6-4736-8dff-9991f10758a7/resource/b4dbdc46-a8a3-4e5d-9565-9f23b1156496/download/indicadores-continuidade-coletivos-2010-2019.zip) e [2020–2029](https://dadosabertos.aneel.gov.br/dataset/d5f0712e-62f6-4736-8dff-9991f10758a7/resource/4493985c-baea-429c-9df5-3030422c71d7/download/indicadores-continuidade-coletivos-2020-2029.zip) para uma pasta chamada `originais`. Executar `python integrar.py originais` na raiz do projeto com Python 3.12, sem pacotes adicionais. O script verifica o SHA-256 dos ZIPs baixados em 13/12/2026. A ANEEL atualiza os arquivos e uma revisão diferente exige nova conferência. Para verificar somente a cópia entregue e regenerar a cobertura, usar `python -c "import integrar; integrar.conferir()"`.

Base derivada disponibilizada sob [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/), com dados da ANEEL e índice histórico NOAA/CPC.
