# Survey sobre LLMs com estudantes e professores

Este repositório reúne os instrumentos, as rotinas de processamento, as figuras e os resultados agregados associados ao artigo **Uso de LLMs e Atividades no Desenvolvimento de Software: Um Survey Exploratório com Estudantes e Professores de Computação**.

Endereço do repositório: [https://github.com/klayndsonadm/survey-llms-estudantes-professores](https://github.com/klayndsonadm/survey-llms-estudantes-professores).

## Conteúdo

| Arquivo ou pasta | Finalidade |
| --- | --- |
| `instrumentos/questionario_estudantes_aplicado.pdf` | Questionário aplicado, com TCLE e os enunciados completos. |
| `instrumentos/roteiro_grupo_focal_planejado.docx` | Roteiro qualitativo original, em branco, organizado em cinco temas. |
| `analise/recalcular.py` | Rotinas de triagem, contagem dos itens fechados e frequência lexical. |
| `resultados_agregados/estatisticas.json` | Contagens e distribuições obtidas do CSV de 67 envios, dos quais 51 foram elegíveis. |
| `resultados_agregados/termos_recorrentes.csv` | Presença dos termos em textos distintos das perguntas Q18 e Q19. |
| `figuras/figura_1_metodologia.png` | Etapas do estudo e integração das fontes. |
| `figuras/figura_2_aprendizagem.png` | Distribuição das respostas a itens selecionados sobre aprendizagem e autonomia. |

O roteiro docente preserva o título de uma versão anterior para manter a integridade do documento-fonte. O artigo e a análise atuais têm foco em estudantes e professores.

## Recorte dos dados e procedimentos

O survey reuniu 67 envios. Dezesseis registros sem uso prévio de LLMs foram excluídos, resultando em 51 respostas elegíveis. Os dois questionários do pré-teste não integram esses 67 envios. As bases válidas variam conforme a pergunta, os campos vazios e as respostas Não se aplica. A exportação com 71 registros não integra este recorte.

O instrumento possui três perguntas abertas: Q17 sobre aprendizagem, Q18 sobre benefícios e Q19 sobre dificuldades ou riscos. A análise lexical complementar se concentra em Q18 e Q19. O processamento normaliza caixa e acentuação, remove palavras funcionais e agrupa variantes explicitadas no código. Cada termo é contado uma vez por texto. A frequência lexical é distinguida da codificação temática contextual.

A etapa docente foi planejada com roteiro de grupo focal. O material efetivamente analisado consiste em três respostas escritas individuais, identificadas no artigo como P1, P2 e P3. Os documentos não são apresentados como transcrição de uma sessão coletiva. A integração com o survey é temática, orientada pela RQ6, sem pareamento individual ou correlação estatística entre as fontes.

## Reprodução das contagens

O script utiliza a biblioteca padrão do Python 3. Sua execução exige o CSV original, mantido fora do repositório público. A partir da pasta principal, utilize:

```bash
python analise/recalcular.py --csv /caminho/privado/survey67.csv --saida resultados_recalculados
```

A rotina confere os 67 envios e as 51 respostas elegíveis e gera `statistics.json`. O conteúdo desse arquivo pode ser comparado ao arquivo público `resultados_agregados/estatisticas.json`. O script não exporta as respostas abertas dos participantes.

## Confidencialidade e disponibilidade

A versão pública contém instrumentos em branco, procedimentos e resultados agregados. O CSV bruto, os horários individuais e os documentos preenchidos pelos professores permanecem fora deste repositório. A publicação de materiais adicionais deve respeitar as condições de consentimento e a preservação da identidade dos participantes.

## Uso de inteligência artificial

O ChatGPT, da OpenAI, apoiou a preparação das rotinas e das figuras, a organização preliminar dos códigos e a revisão da redação. As contagens, distribuições e frequências lexicais decorrem de operações determinísticas aplicadas ao CSV. O apoio de IA não constitui coleta adicional de dados ou validação independente das interpretações. A responsabilidade científica permanece com os autores.
