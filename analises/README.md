# Guia de leitura do notebook estudo.ipynb

O [estudo.ipynb](estudo.ipynb) organiza e analisa os questionários do TCC sobre o uso do ChatGPT em atividades de algoritmos de ordenação. Este guia explica o que cada etapa faz, por que ela existe e como interpretar os resultados.

Na amostra selecionada, **QuickSort apresentou notas predominantemente maiores na condição com IA**. Em **ordenação geral, não apareceu evidência clara de diferença entre as distribuições**. Esses achados descrevem o desempenho nas avaliações e precisam ser lidos junto das limitações da amostra e do procedimento.

Os números deste README foram conferidos com as saídas atuais do notebook e as tabelas exportadas. Se os dados ou critérios forem atualizados, o notebook deve ser reexecutado e os números deste documento, revisados.

## Como usar este guia

Leia as seções 1 a 9 acompanhando os tópicos de mesmo número no notebook. As tabelas trazem os resultados atuais; os links indicam onde conferir os valores completos.

O guia dos arquivos exportados (`saidas/tcc/LEIA-ME.md`, gerado localmente) explica os formatos e a inclusão no LaTeX. Este README se concentra nos conceitos, nas decisões de análise e nos resultados.

### Evidências utilizadas

| Fonte | Para que é usada |
|---|---|
| [Notebook](estudo.ipynb) | Código, critérios de seleção, cálculos e saídas salvas. |
| Duas planilhas de respostas em resultados/ | Notas totais, respostas às questões, declarações de uso de IA e cadastros para vínculo local. |
| Dois arquivos iniciados por Gabarito em resultados/ | Respostas corretas, enunciados, numeração e pontuação dos itens. |
| Dificuldades_Questoes_Ordenacao_e_QuickSort_TCC.xlsx | Classificação pedagógica das questões e critérios resumidos. |
| [Tabelas exportadas](saidas/tcc/resultados_agregados.xlsx) | Conferência dos resultados agregados apresentados neste guia. |
| [Módulo de exportação](exportacao_tcc.py) | Seleção dos artefatos, verificações de identificação e gravação dos arquivos. |

As fontes estatísticas são indicadas perto das explicações correspondentes. Os dados de outros estudos não foram usados como resultados desta pesquisa.

### O que foi informado e o que foi conferido

**Esclarecimento do pesquisador em 17 nov. 2026:** o ChatGPT era permitido durante o próprio questionário. Na condição sem IA, eram permitidos slides das aulas e consultas à internet, com proibição de ChatGPT e outros LLMs. O pesquisador informou que a supervisão seguiu a mesma ideia dos TCCs anteriores; o texto metodológico registra acompanhamento docente do cumprimento das condições, sem presumir cores de identificação, frequência da fiscalização ou presença de monitores. Essa informação complementa o registro anterior do notebook e não altera seus cálculos. O desempenho analisado deve ser interpretado como obtido com os recursos autorizados disponíveis no momento do questionário.

O pesquisador informou que a coleta teve sorteio dos grupos e troca das condições entre os dois instrumentos, com uso do modelo denominado **“6.1 sol”**. Essa denominação é registrada conforme o relato; as planilhas não demonstram, por si sós, a versão usada ou o procedimento de sorteio.

Foi conferido nos arquivos que o primeiro questionário tem **24 questões pontuadas** e o de QuickSort, **20**. Cada questão vale **1 ponto**. A coluna `Pontuação` corresponde ao total de acertos, e esse total foi reproduzido pelos gabaritos.

Segundo a descrição do pesquisador, o primeiro experimento aborda Selection, Insertion, Bubble e Merge Sort. O agrupamento analítico respeita o que cada enunciado efetivamente identifica: não foi criado um bloco exclusivo de Bubble Sort a partir de uma questão que apenas apresenta uma troca de elementos.

## 1. Importar e limpar as planilhas

### 1.1. O que acontece

O notebook abre as planilhas Excel e guarda as tabelas em `brutos`. A importação preserva os arquivos originais. A limpeza dos cadastros ocorre em cópias na memória.

São ajustados espaços extras; e-mails são convertidos para minúsculas. Nas comparações de nomes e cabeçalhos, são desconsiderados acentos e diferenças entre maiúsculas e minúsculas. Matrículas não são completadas automaticamente.

As declarações são organizadas como `Com IA generativa`, `Sem IA generativa`, `Não informada` e `Não reconhecida`. Nesta etapa, dados incompletos ou repetidos são sinalizados para conferência, sem exclusão automática.

### 1.2. Por que fazer isso

Sem padronização, diferenças de digitação podem fazer o programa interpretar o mesmo cadastro como dois valores distintos. Uma sequência de espaços extras, por exemplo, não deve impedir a comparação de dois nomes.

Essa limpeza não autoriza corrigir silenciosamente matrículas, escolher qual resposta repetida é válida ou alterar uma condição declarada. Esses casos exigem uma regra documentada.

**Atenção aos zeros iniciais:** se o Excel já armazenou uma matrícula como número e perdeu seus zeros iniciais, converter o valor para texto não recupera a informação perdida.

## 2. Caracterizar os participantes e definir a amostra

### 2.1. Envio de formulário e participante são unidades diferentes

Uma linha da planilha representa um envio de questionário. Uma pessoa pode aparecer em mais de um instrumento. Portanto, somar as linhas das duas planilhas não fornece o número de participantes distintos.

As planilhas recebidas tinham 19 envios de ordenação geral e 20 de QuickSort. O vínculo pelo nome normalizado igual e único encontrou 17 correspondências.

A busca por similaridade entre os registros restantes usou `SequenceMatcher`, com limite exploratório de 0,80. Não apareceram novos candidatos acima desse limite. Esse índice compara textos: não é uma probabilidade de identidade.

### 2.2. Como se chegou aos 15 participantes

Por decisão do pesquisador, a amostra desta análise inclui somente participantes vinculados nos dois instrumentos que alternaram a condição declarada.

| Etapa do recorte | Ordenação geral | QuickSort |
|---|---:|---:|
| Envios recebidos | 19 | 20 |
| Envios sem correspondência pelo critério adotado | 2 | 3 |
| Envios dos dois participantes que declararam sem IA nas duas avaliações | 2 | 2 |
| Envios mantidos | **15** | **15** |

Os dois participantes com declarações sem IA nas duas avaliações foram desconsiderados provisoriamente. Os envios sem correspondência também ficaram fora do recorte, pois foi definido trabalhar com o mesmo conjunto de pessoas nos dois experimentos.

Essas decisões não apagam os registros originais. A base selecionada é criada separadamente em `dados_analise`.

Fonte: [fluxo da análise](saidas/tcc/resultados_agregados.xlsx) e seção 2.5 do notebook.

### 2.3. Como as condições se distribuem

| Combinação declarada nos dois instrumentos | Participantes | Ordenação geral | QuickSort |
|---|---:|---|---|
| Com IA em ordenação e sem IA em QuickSort | 7 | Com IA | Sem IA |
| Sem IA em ordenação e com IA em QuickSort | 8 | Sem IA | Com IA |

Essa tabela descreve os vínculos observados; não reconstrói a cronologia da aplicação nem os registros originais do sorteio.

Dentro de **ordenação geral**, a comparação é entre 7 pessoas com IA e 8 pessoas sem IA. Dentro de **QuickSort**, é entre 8 pessoas com IA e 7 sem IA. Cada pessoa aparece em somente uma condição em cada questionário.

Isso explica a escolha de comparações entre grupos distintos dentro de cada experimento. Uma comparação pareada exigiria comparar medidas da mesma pessoa nas condições de interesse. Reunir os dois instrumentos para essa finalidade também exigiria considerar suas diferenças de conteúdo, escala e momento de aplicação.

Ter nomes diferentes e únicos verifica a organização dos grupos, mas não comprova independência das respostas, ausência de colaboração ou validade do sorteio.

Fonte: [distribuição por condição](saidas/tcc/resultados_agregados.xlsx). A distinção entre amostras independentes e pareadas é tratada na [documentação do Mann–Whitney](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.mannwhitneyu.html).

## 3. Calcular as estatísticas descritivas

### 3.1. O que cada medida significa

| Medida | Explicação |
|---|---|
| n | Quantidade de participantes do grupo. |
| Média | Soma das notas dividida pelo número de notas válidas. |
| Mediana | Centro das notas colocadas em ordem; com quantidade par, média dos dois valores centrais. |
| Desvio padrão — DP | Medida de dispersão das notas ao redor da média, na mesma unidade da nota. |
| Mínimo e máximo | Menor e maior nota observadas. |
| Q1 e Q3 | Quartis de 25% e 75%, calculados no notebook com interpolação linear. |
| Ausências | Notas que não estão disponíveis para o cálculo. |

O código usa desvio padrão **amostral**, com `ddof=1`: sua fórmula divide a soma dos desvios quadráticos por `n − 1`. Os quartis podem ser fracionários mesmo com notas inteiras por causa da interpolação.

### 3.2. Por que olhar mais de uma medida

A média resume o conjunto, mas pode ser influenciada por notas extremas. A mediana oferece outra leitura do centro. O desvio padrão e os quartis ajudam a enxergar o quanto as notas variam.

As medidas se complementam. Uma diferença de média pode coexistir com grande sobreposição entre os grupos.

### 3.3. Resultados atuais

| Experimento | Condição | n | Média | Mediana | DP |
|---|---|---:|---:|---:|---:|
| Ordenação geral, até 24 pontos | Com IA | 7 | 12,00 | 12,00 | 5,74 |
| Ordenação geral, até 24 pontos | Sem IA | 8 | 14,00 | 12,50 | 6,93 |
| QuickSort, até 20 pontos | Com IA | 8 | 16,38 | 16,50 | 3,42 |
| QuickSort, até 20 pontos | Sem IA | 7 | 9,43 | 9,00 | 4,72 |

Não há notas ausentes na amostra selecionada. As análises preservam a escala de cada questionário. Não é necessário normalizar 24 e 20 pontos para comparar as condições **dentro do mesmo instrumento**.

Fontes: [descritivas de ordenação](saidas/tcc/resultados_agregados.xlsx) e [descritivas de QuickSort](saidas/tcc/resultados_agregados.xlsx). A tabela da etapa 3 também preserva mínimo, máximo e quartis.

## 4. Gerar histogramas e boxplots

### 4.1. Histograma: onde as notas se concentram

Cada barra conta quantas notas caem em um intervalo. Neste notebook, os intervalos têm largura de 1 ponto, centrados nas notas inteiras. Dentro de cada experimento, as duas condições usam os mesmos limites e a mesma escala vertical.

O gráfico ajuda a observar concentração, dispersão e notas afastadas do restante. As barras representam contagens, e os grupos têm tamanhos ligeiramente diferentes, sempre indicados no título. Conceito: [histogramas no manual do NIST](https://www.itl.nist.gov/div898/handbook/eda/section3/histogra.htm).

### 4.2. Boxplot: centro, dispersão e valores destacados

A linha dentro da caixa é a mediana. A caixa vai de Q1 a Q3; sua amplitude é `Q3 − Q1`. As hastes alcançam as notas mais extremas dentro de 1,5 vez essa amplitude a partir dos quartis.

Notas além desse limite aparecem como pontos. Esse destaque é uma regra visual de distância; não comprova erro e não determina exclusão. Todos esses valores continuam na análise. Conceito: [boxplots com limites no NIST](https://www.itl.nist.gov/div898/handbook/eda/section3/boxplot.htm).

### 4.3. O que observar neste estudo

Em ordenação geral, há dispersão e sobreposição entre as condições. Em QuickSort, o centro das notas com IA aparece acima do centro das notas sem IA. Essa leitura visual acompanha as estatísticas descritivas, mas o gráfico não testa significância.

- [Distribuições de ordenação geral](../imagens/notebook_ordenacao_distribuicao.png).
- [Distribuições de QuickSort](../imagens/notebook_quicksort_distribuicao.png).

## 5. Comparar o desempenho observado

As diferenças são calculadas sempre na direção **com IA menos sem IA**. Valor positivo significa medida maior com IA; negativo, maior sem IA.

| Experimento | Diferença de média | Diferença de mediana |
|---|---:|---:|
| Ordenação geral | −2,00 pontos | −0,50 ponto |
| QuickSort | +6,95 pontos | +7,50 pontos |

Esses números respondem quanto as medidas diferem na amostra. Ainda não respondem como a diferença se comporta sob um modelo estatístico ou qual é sua incerteza.

Fontes: [comparação de ordenação](saidas/tcc/resultados_agregados.xlsx) e [comparação de QuickSort](saidas/tcc/resultados_agregados.xlsx).

## 6. Aplicar Mann–Whitney U e calcular Cliff's Delta

### 6.1. Por que usar Mann–Whitney U

O teste usa a ordenação conjunta das notas para comparar dois grupos independentes. A hipótese nula de trabalho é que as distribuições sejam iguais; a alternativa bilateral admite diferença em qualquer direção.

Foi adotado um procedimento por postos para os grupos pequenos deste recorte. A escolha não veio de um teste prévio de normalidade. O Mann–Whitney não exige o modelo normal de notas, mas continua dependendo de pressupostos de independência e comparabilidade.

Ele não é, em geral, um teste específico de médias ou medianas. Uma interpretação exclusivamente como diferença de localização exige condições adicionais sobre as distribuições. Referência: [documentação do Mann–Whitney](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.mannwhitneyu.html).

### 6.2. O que a estatística U representa

U considera comparações entre as notas dos dois grupos. Na direção usada aqui, soma uma unidade quando uma nota com IA supera uma sem IA e meia unidade quando há empate.

Em QuickSort há `8 × 7 = 56` comparações entre notas. Os resultados correspondem a 48 comparações com nota maior com IA, 5 no sentido contrário e 3 empates:

```text
U com IA = 48 + 0,5 × 3 = 49,5
```

O resultado é uma estatística entre grupos; não é a nota de um participante.

### 6.3. Por que calcular o valor-p por permutação exaustiva

As notas têm empates e os grupos têm 7 e 8 participantes. O código considera todas as `C(15, 7) = 6.435` alocações das notas entre grupos com esses tamanhos.

Em cada alocação, recalcula U com postos médios para empates. O valor-p bilateral é duas vezes a menor proporção das caudas, limitado a 1. A convenção e a enumeração são descritas na [documentação de permutação](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.permutation_test.html).

Como todas as alocações são enumeradas, esse valor-p não depende de semente aleatória. “Exato” se refere ao cálculo sob o modelo de permutação adotado. Não demonstra que as alocações reproduzem o sorteio real, especialmente após a seleção dos participantes.

As funções estatísticas estão implementadas no notebook com NumPy, pandas e a biblioteca padrão do Python. As páginas do SciPy são referências técnicas; o pacote SciPy não é usado como dependência dessa implementação.

### 6.4. Como interpretar o valor-p

O valor-p descreve a extremidade do resultado sob o modelo nulo e seus pressupostos. Não é a probabilidade de a hipótese nula ser verdadeira, nem a probabilidade de o ChatGPT funcionar. Também não mede a magnitude ou a importância prática da diferença. Essas distinções são ressaltadas pela [American Statistical Association](https://www.amstat.org/asa/files/pdfs/p-valuestatement.pdf).

O notebook não aplica um nível de significância como se tivesse sido definido antes da coleta. Se **5% fosse adotado como referência**, QuickSort ficaria abaixo desse limite, inclusive após Holm; ordenação geral ficaria acima. Essa leitura condicional não estabelece retroativamente um protocolo.

### 6.5. Por que existe um valor-p ajustado por Holm

São feitos dois testes, um por experimento. O ajuste de Holm considera a família de comparações para controlar o erro de rejeitar ao menos uma hipótese nula verdadeira. Pode ser usado mesmo com dependência entre os testes, relevante porque os mesmos participantes aparecem nos dois instrumentos. Referência: [documentação de ajuste de valores-p do R](https://stat.ethz.ch/R-manual/R-devel/library/stats/html/p.adjust.html).

O ajuste modifica a leitura conjunta dos valores-p, não as notas ou o Delta. Não corrige falhas do desenho ou da seleção.

### 6.6. Cliff's Delta: a direção e a predominância entre notas

O Delta é a quantidade de comparações com nota maior com IA menos a quantidade no sentido contrário, dividida pelo total. Empates contribuem zero. Essa definição aparece em [Hogarty e Kromrey, p. 2 do PDF](https://support.sas.com/resources/papers/proceedings/proceedings/sugi24/Posters/p238-24.pdf).

```text
Delta de QuickSort = (48 − 5) / 56 = 0,767857…
```

O índice varia de −1 a +1. Seu sinal indica a direção da predominância; zero corresponde a equilíbrio dessas comparações. Não significa que as distribuições sejam idênticas. **Delta de 0,768 não significa melhora de 76,8%.** O índice também não está na unidade de pontos da prova.

### 6.7. Intervalo de confiança e bootstrap

O intervalo acrescenta informação sobre a incerteza da estimativa do Delta. Foi calculado por bootstrap percentil: reamostrar com reposição dentro de cada condição, recalcular o índice e usar os percentis de 2,5% e 97,5% dos resultados.

São 20.000 reamostragens, com sementes 20261111 para ordenação e 20261112 para QuickSort. Uma semente permite reproduzir a simulação. Método: [documentação de bootstrap](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bootstrap.html).

O nível de 95% descreve a cobertura pretendida do procedimento em repetições, sob suas condições. Não significa que 95% dos participantes estejam nesse intervalo. Aqui, os intervalos são aproximados, individuais e não ajustados para múltiplas comparações. Grupos pequenos limitam sua precisão e cobertura real.

### 6.8. Resultados e interpretação

| Experimento | U com IA | p bilateral | p de Holm | Delta | IC aproximado de 95% do Delta |
|---|---:|---:|---:|---:|---|
| Ordenação geral | 25,5 | 0,799378 | 0,799378 | −0,089286 | −0,714286 a +0,517857 |
| QuickSort | 49,5 | 0,009946 | 0,019891 | +0,767857 | +0,303571 a +1,000000 |

**Ordenação geral:** a média foi menor com IA, mas o Delta ficou próximo de zero e seu intervalo abrange direções opostas. O teste não mostrou evidência clara de distribuições diferentes. Isso não demonstra equivalência nem ausência de diferença relevante.

**QuickSort:** as notas com IA foram predominantemente maiores. O valor-p ajustado foi baixo e o intervalo estimado do Delta ficou positivo. Sob os pressupostos da análise, há evidência de diferença associada à condição, nesta amostra.

Não se pode concluir que a diferença entre os resultados dos dois experimentos seja, ela própria, estatisticamente demonstrada. Obter um valor-p baixo em um e alto no outro não é um teste de interação entre condição e conteúdo.

Fonte dos números: [resultados inferenciais consolidados](saidas/tcc/resultados_agregados.xlsx).

## 7. Analisar acertos por questão, conteúdo e dificuldade

### 7.1. Conferir a correção

O enunciado completo relaciona cada coluna de resposta ao item correto do gabarito. Ajustam-se espaços e representações numéricas, como `5` e `5.0`. Não se usa similaridade de texto para aceitar respostas.

Os gabaritos numeram “Condição da atividade” como questão 1, com valor zero. Assim, a questão objetiva 1 corresponde à questão 2 do gabarito. As tabelas preservam as duas numerações.

A soma dos acertos coincidiu com todas as **30 pontuações dos 15 participantes**: 196 pontos somados em ordenação e 197 em QuickSort. Isso verifica consistência entre arquivos, sem ser uma validação independente do conteúdo do gabarito.

Fonte: [auditoria dos gabaritos](saidas/tcc/resultados_agregados.xlsx).

### 7.2. Por que agrupar por conteúdo

O total da prova pode esconder diferenças entre itens. O agrupamento permite descrever em quais conteúdos houve mais ou menos acertos.

Em ordenação geral, as 24 questões foram organizadas em 8 de Insertion Sort, 6 de Selection Sort, 6 de Merge Sort, 2 de conceitos gerais e troca de elementos e 2 de comparação entre algoritmos. As 20 questões do segundo instrumento são de QuickSort.

Esses grupos seguem a leitura dos enunciados registrada no código, não a tentativa de maximizar diferenças observadas. As categorias amplas do arquivo de dificuldades são preservadas como informação da fonte, sem substituir esse agrupamento.

Fontes: [conteúdos de ordenação](saidas/tcc/resultados_agregados.xlsx), [mapa de ordenação](saidas/tcc/resultados_agregados.xlsx) e [mapa de QuickSort](saidas/tcc/resultados_agregados.xlsx).

### 7.3. Como o percentual é calculado

Para uma questão, o denominador é o número de participantes da condição. Para um conteúdo ou faixa, é esse número multiplicado pela quantidade de questões.

Por exemplo, as 6 questões difíceis de QuickSort geram `8 × 6 = 48` respostas possíveis na condição com IA. Foram 33 acertos: `33 / 48 × 100 = 68,75%`.

**68,75% dos acertos possíveis não significa que 68,75% dos estudantes dominaram o conteúdo.** A mesma pessoa contribui com várias respostas. Não se aumenta artificialmente o tamanho da amostra tratando cada resposta como um participante independente.

### 7.4. Dificuldade estimada e acertos observados

O arquivo de dificuldades classifica demanda cognitiva: fácil, média ou difícil. Sua aba Resumo, linhas 10–15, define as categorias como julgamentos pedagógicos, não como medidas empíricas validadas pelas taxas de acerto.

Uma questão classificada como difícil pode ter muitos acertos com apoio de IA. A classificação não muda por causa disso, nem passa a ter mais peso na nota. A data e a independência da classificação em relação aos resultados precisam ser documentadas para uma interpretação metodológica mais forte.

### 7.5. Resultados por dificuldade estimada

| Experimento | Dificuldade | Itens | Acertos com IA | Acertos sem IA | Diferença |
|---|---|---:|---:|---:|---:|
| Ordenação geral | Fácil | 8 | 58,93% | 65,62% | −6,70 p.p. |
| Ordenação geral | Média | 9 | 50,79% | 56,94% | −6,15 p.p. |
| Ordenação geral | Difícil | 7 | 38,78% | 51,79% | −13,01 p.p. |
| QuickSort | Fácil | 7 | 85,71% | 63,27% | +22,45 p.p. |
| QuickSort | Média | 7 | 89,29% | 44,90% | +44,39 p.p. |
| QuickSort | Difícil | 6 | 68,75% | 30,95% | +37,80 p.p. |

**Ponto percentual** é a subtração entre dois percentuais. Não é a variação relativa em porcentagem. O cálculo usa a precisão completa antes do arredondamento; por isso, subtrair os valores já arredondados pode produzir diferença de 0,01.

Em ordenação, os percentuais foram maiores sem IA nas três faixas. Em QuickSort, foram maiores com IA nas três. Isso é uma comparação **descritiva e exploratória**: não foram feitos testes por faixa ou questão. Não se demonstrou que o efeito da condição varie conforme a dificuldade.

Fontes: [dificuldades de ordenação](saidas/tcc/resultados_agregados.xlsx) e [dificuldades de QuickSort](saidas/tcc/resultados_agregados.xlsx). Os detalhes de cada item estão nas tabelas [de ordenação](saidas/tcc/resultados_agregados.xlsx) e [de QuickSort](saidas/tcc/resultados_agregados.xlsx).

## 8. Verificar a sensibilidade dos resultados

### 8.1. Por que fazer verificações de robustez

Com poucos participantes, uma observação pode alterar bastante uma medida. A etapa 8 pergunta como os resultados mudam diante de perturbações específicas, sem escolher exclusões para obter resultados mais favoráveis.

“Robustez”, aqui, tem alcance delimitado: influência individual, método de cálculo do valor-p e variação numérica do bootstrap. Não é uma certificação de todo o estudo.

### 8.2. Retirar temporariamente uma pessoa

São 15 cenários. Em cada um, a mesma pessoa é retirada das duas avaliações, restando 14 participantes vinculados. Os testes continuam separados por experimento e o ajuste de Holm é recalculado para os dois resultados daquele cenário.

A base principal permanece com 15 pessoas. Nenhum cenário é usado como nova exclusão definitiva.

| Experimento | Diferença de média nos cenários | Delta nos cenários | p de Holm nos cenários |
|---|---|---|---|
| Ordenação geral | −4,000 a −0,571 ponto | −0,250 a +0,020 | 0,462870 a 1,000000 |
| QuickSort | +6,208 a +8,542 pontos | +0,729 a +0,958 | 0,003996 a 0,042624 |

Em QuickSort, a direção positiva do Delta se manteve nos 15 cenários. Em ordenação, houve 11 cenários com Delta negativo, 3 com zero e 1 positivo. A predominância observada em QuickSort resistiu à retirada individual; a direção do Delta próximo de zero em ordenação foi mais sensível.

Essas faixas são extremos de cenários, **não intervalos de confiança**. Os cenários se sobrepõem e não são repetições independentes.

Fontes: [robustez de ordenação](saidas/tcc/resultados_agregados.xlsx), [direções em ordenação](saidas/tcc/resultados_agregados.xlsx) e [robustez de QuickSort](saidas/tcc/resultados_agregados.xlsx).

### 8.3. Comparar formas de calcular o valor-p

O método principal é a permutação exaustiva. Como diagnóstico, foi usada a aproximação normal com correção para empates e continuidade de 0,5, conforme a [documentação do Mann–Whitney](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.mannwhitneyu.html).

| Experimento | p de Holm por permutação | p de Holm pela aproximação |
|---|---:|---:|
| Ordenação geral | 0,799378 | 0,815663 |
| QuickSort | 0,019891 | 0,028921 |

Os valores diferem, mas a separação entre um resultado com p elevado em ordenação e outro com p mais baixo em QuickSort permanece. A aproximação não substitui o método principal.

Fonte: [comparação dos métodos](saidas/tcc/resultados_agregados.xlsx).

### 8.4. Mudar sementes e aumentar o bootstrap

Foram comparadas as 20.000 reamostragens principais com outra semente e com uma configuração de 100.000 reamostragens.

Em QuickSort, os limites apresentados permaneceram em aproximadamente 0,304 e 1,000 nas três configurações. Em ordenação, o limite inferior ficou em aproximadamente −0,714 e o superior variou entre 0,500 e 0,518.

Essa proximidade indica pouca variação numérica nas configurações avaliadas. Não aumenta o número de participantes, não elimina viés e não comprova cobertura correta do intervalo. Os intervalos continuam aproximados.

Fonte: [sensibilidade dos intervalos](saidas/tcc/resultados_agregados.xlsx).

## 9. Exportar tabelas e gráficos

O notebook chama [exportacao_tcc.py](exportacao_tcc.py) para gravar apenas as tabelas selecionadas e os gráficos agregados.

| Saída | Uso |
|---|---|
| [resultados_agregados.xlsx](saidas/tcc/resultados_agregados.xlsx) | Consultar as 26 tabelas em uma pasta de trabalho. |
| CSVs em ordenacao/, quicksort/ e geral/ | Reutilizar as tabelas completas e conferir a precisão numérica. |
| Arquivos .tex | Inserir versões compactas das tabelas no documento. |
| PNG e PDF dos quatro gráficos | Usar imagens de 300 dpi ou figuras com elementos vetoriais. |
| `incluir_resultados.tex` (gerado localmente) | Consultar as inclusões de tabelas e figuras para o LaTeX. |
| `manifesto.json` (gerado localmente) | Conferir fontes e hashes dos arquivos gerados. |
| [versoes.json](saidas/tcc/versoes.json) | Identificar as versões usadas na execução. |

O repositório publica a planilha consolidada com as 26 tabelas e o registro de versões. O notebook gera localmente os CSVs, as tabelas LaTeX, os gráficos, o manifesto e o guia de exportação. Esses formatos adicionais não são versionados.

As tabelas exportadas são reabertas e comparadas aos objetos calculados. As figuras têm suas assinaturas de formato conferidas. Os hashes das fontes são comparados para confirmar que os originais permaneceram intactos.

**Hash** é um resumo criptográfico do conteúdo de um arquivo, usado como uma “impressão digital”. Uma alteração normalmente muda esse resumo. Ele ajuda a identificar versões e mudanças, mas não demonstra que os dados estejam corretos ou que uma análise seja válida.

O Tcc.tex permanece preservado. As tabelas LaTeX foram geradas, mas não foram compiladas automaticamente neste ambiente. O guia do pacote (`saidas/tcc/LEIA-ME.md`, gerado localmente) explica como incluí-las.

## Como reproduzir o notebook

As planilhas originais devem estar disponíveis localmente em `analises/resultados/`, com acesso autorizado. Essa pasta não é publicada no GitHub. Sem esses arquivos, é possível consultar o código e os resultados agregados, mas não refazer a análise completa.

O notebook é publicado sem saídas salvas. Os resultados estão na [planilha consolidada](saidas/tcc/resultados_agregados.xlsx) e no [TCC](../Tcc.pdf).

### Preparar o ambiente

Na raiz do repositório, caso o ambiente ainda não exista:

```powershell
python -m venv analises/.venv
.\analises\.venv\Scripts\python.exe -m pip install -r analises/requirements.txt
```

Abra o notebook e selecione o Python desse ambiente como kernel. A pasta de execução deve ser **analises/**, pois o código usa caminhos relativos como `resultados/`.

Execute as células de cima para baixo. A célula que instala pandas e IPython pode ser dispensada se as dependências já estiverem instaladas por [requirements.txt](requirements.txt). As dependências completas estão nesse arquivo.

### O que os principais objetos guardam

| Objeto | Conteúdo | Destinado à exportação? |
|---|---|---|
| `brutos` | Tabelas importadas, inclusive dados cadastrais e respostas individuais. | Não. |
| `_cadastro_privado` | Cadastros usados nas conferências e vínculos locais. | Não. |
| `registros` | Origem e condição dos envios, com código de registro e linha de origem. | Não. |
| `_pares_mantidos` | Correspondência local entre os 15 participantes nos instrumentos. | Não. |
| `dados_analise` | Código local de participante, condição e nota em cada experimento. | Não, por ser individual. |
| `descritivas_ordenacao` e `descritivas_quicksort` | Resumos das notas por condição. | Sim, de forma agregada. |
| `resultados_inferenciais` | U, valores-p, Delta e configurações dos testes. | Sim. |
| `acertos_questoes_*` e `acertos_dificuldade_*` | Resumos por item e dificuldade. | Sim. |
| `robustez_*` | Resumos dos cenários de sensibilidade. | Sim; os detalhes por pessoa ficam fora. |

O prefixo `_` é uma convenção de organização do código, não uma proteção de acesso. Dados pessoais continuam na memória do kernel durante a sessão. Ao encerrar esse trabalho, reinicie o kernel.

### Verificações já implementadas

O notebook verifica preservação de linhas na importação, coerência de contagens, unicidade dos vínculos, correspondência dos mesmos participantes e alternância das condições. Usa exemplos fictícios para conferir funções de limpeza, correção, estatística e seleção.

Os gabaritos reproduziram as 30 notas selecionadas. As 44 questões foram relacionadas às dificuldades sem alterar os totais de acertos. A exportação reabre tabelas, procura identificadores nas saídas selecionadas e verifica a preservação das fontes por hash.

Essas verificações tratam da implementação e da consistência entre arquivos. Não substituem revisão metodológica, conferência do sorteio, documentação da aplicação ou avaliação ética.

## Alcance das conclusões e informações ainda não documentadas

A interpretação atual deve manter estes limites:

- **Amostra:** são 15 participantes após um recorte definido durante a organização da análise. Excluir registros sem vínculo e condições divergentes pode alterar a composição da amostra.
- **Identidade:** o nome normalizado igual e único é o critério autorizado de vínculo; ainda pode haver limitações cadastrais.
- **Condição:** a planilha registra uma declaração. O relato de sorteio e uso da ferramenta não é uma auditoria do uso efetivo.
- **Desenho cruzado:** a análise principal é separada por instrumento. Não controla conjuntamente efeitos de período, sequência ou influência da atividade anterior.
- **Instrumentos:** os conteúdos e as questões são diferentes. Percentuais semelhantes de dificuldade estimada não tornam os formulários equivalentes.
- **Incerteza:** grupos de 7 e 8 participantes limitam a precisão. Resultado inconclusivo não demonstra equivalência.
- **Desfecho:** nota obtida durante uma avaliação com apoio disponível não comprova aprendizagem independente, domínio posterior ou retenção.
- **Documentação:** permanecem sem confirmação documental completa a cronologia, registros do sorteio, recrutamento, consentimento, regras detalhadas de uso e aspectos éticos. O semestre 2026.2 consta nos nomes dos arquivos, mas sua correspondência com o período de aplicação ainda precisa ser documentada.

Uma formulação compatível com os resultados é:

> Na amostra selecionada, a condição declarada de uso de IA esteve associada a notas predominantemente maiores no questionário de QuickSort. No questionário de ordenação geral, não foi encontrada evidência clara de diferença entre as distribuições. As verificações de sensibilidade mantiveram a direção observada em QuickSort, mas os resultados permanecem limitados à amostra, às avaliações e às condições documentadas.

Essa redação descreve os achados atuais. A conclusão final do TCC deve ser revisada com a documentação completa do estudo e com a distinção entre desempenho em uma atividade e aprendizagem.
