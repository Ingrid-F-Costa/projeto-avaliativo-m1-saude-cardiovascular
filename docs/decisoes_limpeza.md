# Decisões de limpeza

Base: indicadores de saúde cardiovascular (BRFSS 2015, cópia didática). Variável alvo: HeartDiseaseorAttack, preservada nos arquivos finais. A base bruta tem 254.880 linhas e 23 colunas.

## Ordem das etapas e por quê

1. Remover cópias exatas.
2. Marcar códigos inválidos como ausentes (regras do dicionário).
3. Dividir em treino (80%) e teste (20%).
4. Aprender mediana e moda somente no treino e aplicar nos dois conjuntos.
5. Padronizar tipos e criar a coluna derivada.
6. Exportar e conferir.

Justificativa da ordem: as regras que dependem apenas do dicionário de dados (cópias exatas e códigos inválidos) não usam informação estatística da base, então podem ser aplicadas antes da divisão sem risco. Já a mediana e a moda são estatísticas calculadas a partir dos dados. Se elas fossem calculadas com a base inteira, o conjunto de teste influenciaria o valor usado para preencher o treino, e o teste deixaria de ser uma amostra realmente nova para o modelo. Por isso a divisão vem antes: as regras são aprendidas só no treino e depois apenas aplicadas ao teste, o que evita vazamento de dados.

## Decisão 1: cópias exatas

- Problema: 1.200 linhas com id repetido e respostas idênticas em todas as colunas.
- Afetado: base inteira, antes da divisão.
- Ação: remover as cópias, mantendo a primeira ocorrência de cada id.
- Justificativa: um id repetido com as mesmas respostas é o mesmo registro lançado mais de uma vez. Mantê-lo daria peso extra a uma única pessoa e, pior, se a divisão ocorresse antes, a mesma ficha poderia cair no treino e no teste, inflando artificialmente o desempenho medido. Removendo antes de dividir, cada registro aparece uma única vez.
- Impacto: de 254.880 para 253.680 linhas.
- Alternativa considerada: manter todas as linhas e tratar o problema depois. Foi descartada porque o risco de a mesma ficha aparecer nos dois conjuntos compromete a avaliação, e a remoção é segura, já que as linhas são idênticas.

## Decisão 2: respostas iguais com ids diferentes

- Problema: ignorando o id, existem 24.006 linhas repetidas. Dessas, 1.200 são as cópias exatas da decisão 1. As outras 22.806 têm ids diferentes.
- Ação: manter.
- Justificativa: a base é composta quase só por variáveis binárias e por faixas pequenas, então é esperado que pessoas diferentes tenham exatamente o mesmo conjunto de respostas. Como cada uma tem um id próprio, são registros distintos e não há evidência de que sejam a mesma pessoa. Removê-las apagaria informação legítima e distorceria a distribuição real da população.
- Impacto: nenhuma linha removida.
- Alternativa considerada: remover todas as linhas com respostas repetidas, independentemente do id. Foi descartada porque eliminaria milhares de pessoas reais e enviesaria a base, principalmente nos perfis mais comuns.

## Decisão 3: códigos fora do domínio

- Problema: HighBP com valor 9 (652 linhas antes da remoção das cópias, 650 depois) e Age com valor 99 (402 antes, 400 depois). O dicionário aceita só 0 ou 1 em HighBP e de 1 a 13 em Age.
- Ação: trocar por valor ausente e depois preencher com a moda do treino (HighBP = 0 e Age = 9).
- Justificativa: esses códigos não pertencem ao domínio definido e provavelmente representam respostas ignoradas ou não informadas. Não há base para atribuir um significado a eles, então o correto é tratá-los como ausentes. Como se trata de variáveis categóricas, a moda é a escolha adequada, pois a mediana e a média poderiam gerar um valor que não corresponde a nenhuma categoria real.
- Impacto: 650 valores em HighBP e 400 em Age viraram ausentes e foram preenchidos.
- Alternativa considerada: remover as linhas ou criar uma categoria "desconhecido". Remover perderia registros inteiros por causa de uma única coluna, e criar uma categoria nova mudaria o domínio previsto no dicionário.

## Decisão 4: BMI impossível e extremo

- Problema: 201 linhas com BMI igual a -5 e 505 acima de 98 (até 160).
- Ação: valores fora da faixa de 12 a 98 viraram ausentes (700 após remover cópias). Valores altos mas plausíveis (de 61 a 98) foram mantidos.
- Justificativa: valor negativo é fisicamente impossível, e valores como 160 estão muito acima do que é possível para um ser humano, o que indica erro de registro. Já valores altos dentro da faixa, embora raros, existem em pessoas com obesidade grave, então um valor extremo não é necessariamente erro. O histograma mostra uma cauda longa à direita, e por isso a limpeza foi limitada a valores impossíveis. A faixa de 12 a 98 foi escolhida como limite de plausibilidade e não como critério diagnóstico.
- Impacto: 700 valores marcados e depois preenchidos com a mediana do treino (27).
- Alternativa considerada: cortar por quartis (IQR) ou limitar os extremos ao valor máximo. O IQR removeria casos reais de obesidade, e limitar os extremos criaria valores artificiais.

## Decisão 5: valores ausentes

- Problema: ausentes originais em BMI (5.025), MentHlth (804) e PhysHlth (2.209), mais os criados nas decisões 3 e 4.
- Ação: preencher com a mediana do treino em BMI, MentHlth e PhysHlth, e com a moda do treino em HighBP e Age. Regras aprendidas: BMI = 27, MentHlth = 0, PhysHlth = 0, HighBP = 0, Age = 9.
- Justificativa: o BMI tem cauda longa, e a média seria puxada pelos valores altos, enquanto a mediana representa melhor o valor típico. Em MentHlth e PhysHlth a maioria das pessoas relata zero dias de problema, então a mediana é 0 e a média daria um valor sem sentido para a maior parte dos casos. As variáveis categóricas usam a moda pelo motivo já descrito. Todas as regras foram calculadas apenas no treino.
- Impacto no treino: HighBP 529, BMI 4.531, MentHlth 638, PhysHlth 1.742 e Age 327 preenchidos. No teste: HighBP 121, BMI 1.169, MentHlth 162, PhysHlth 458 e Age 73.
- Alternativa considerada: apagar as linhas com ausentes ou usar a média. Apagar descartaria cerca de 3% da base sem necessidade, e a média é sensível aos extremos.

## Decisão 6: divisão em treino e teste

- Ação: 80% treino e 20% teste, semente fixa 42, estratificada pela variável alvo.
- Resultado: treino com 202.944 linhas e teste com 50.736. Proporção do alvo de 0,0942 nos dois.
- Justificativa: a semente fixa garante que qualquer pessoa que rode o projeto obtenha exatamente a mesma divisão, o que torna o trabalho reproduzível. A estratificação é necessária porque apenas cerca de 9% dos registros têm alvo igual a 1, e uma divisão puramente aleatória poderia gerar conjuntos com proporções diferentes dessa classe.
- Observação: as remoções foram feitas antes da divisão para não alterar a proporção final entre treino e teste.
- Alternativa considerada: divisão aleatória sem estratificação. Foi descartada pelo desbalanceamento do alvo.

## Decisão 7: identificador id_registro_didatico

- Uso: detectar cópias exatas e conferir que nenhum id aparece ao mesmo tempo no treino e no teste.
- Nas saídas: o id foi mantido como primeira coluna dos arquivos finais, apenas para rastreabilidade, permitindo localizar o registro original. Ele não deve ser usado como variável de análise, pois é só um identificador e não carrega informação sobre a saúde da pessoa.
- Alternativa considerada: remover o id dos arquivos finais. Foi descartada para não perder a rastreabilidade, e basta orientar que a coluna seja ignorada na modelagem.

## Decisão 8: padronização e coluna derivada

- Padronização: nomes originais das colunas mantidos para bater com o dicionário. Colunas de código convertidas para inteiro pequeno. Nenhuma conversão falhou.
- Coluna derivada: soma_dias_saude_nao_boa, igual a MentHlth mais PhysHlth.
- Finalidade e limitações: a coluna resume em um único número a carga de dias com saúde mental ou física ruim no último mês. Ela não representa dias únicos, porque o mesmo dia pode ter sido contado nas duas variáveis, e por isso a soma pode chegar a 60 mesmo o mês tendo no máximo 31 dias. Deve ser lida como um indicador de carga e não como contagem de dias de calendário.

## Observações dos gráficos

- Alvo: o gráfico mostra forte desbalanceamento, com cerca de 9% de registros positivos e 91% negativos. Isso justificou a estratificação na divisão e indica que, em uma etapa futura de modelagem, a acurácia sozinha seria uma métrica enganosa.
- BMI: a distribuição concentra-se em torno de 27 e tem cauda longa à direita, com poucos valores muito altos. Isso apoiou o uso da mediana e a decisão de remover apenas valores impossíveis, mantendo os extremos plausíveis.
- Idade: os registros estão distribuídos pelas 13 faixas etárias, com maior presença nas faixas mais altas, e a moda (9) foi usada para preencher os códigos inválidos. Por ser uma variável de faixas, o resultado deve ser interpretado como categoria e não como idade em anos.