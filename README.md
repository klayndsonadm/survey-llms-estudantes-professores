# Survey sobre LLMs com estudantes e professores

Este pacote reúne os instrumentos e os resultados agregados associados ao artigo **Uso de LLMs e Atividades no Desenvolvimento de Software: Um Survey Exploratório com Estudantes e Professores de Computação**.

O repositório ainda precisa ser criado. O endereço abaixo é um modelo editorial, e não uma página já publicada:

`https://github.com/SEU-USUARIO/survey-llms-estudantes-professores`

## Conteúdo

- `instrumentos/questionario_estudantes_aplicado.pdf`: instrumento aplicado, com TCLE e todas as questões.
- `instrumentos/roteiro_grupo_focal_planejado.docx`: roteiro qualitativo original, sem respostas. O título de uma versão anterior permanece no arquivo para preservar o documento-fonte; o artigo atual tem foco em estudantes e professores.
- `instrumentos/resumo_questoes_survey.csv`: resumo das 19 questões principais, seus formatos e vínculos com as RQs.
- `analise/recalcular.py`: rotinas de triagem, contagens e frequência lexical.
- `resultados_agregados/estatisticas.json`: resultados obtidos exclusivamente do CSV de 67 envios, com 51 respostas elegíveis.
- `resultados_agregados/termos_recorrentes.csv`: presença dos termos em textos distintos das perguntas Q18 e Q19.
- `figuras/`: figuras derivadas dos dados agregados e fonte do desenho metodológico.

## O que os dados sustentam

O survey contém 67 envios; 16 foram excluídos por ausência de uso prévio de LLMs e 51 foram elegíveis. Os dois questionários do pré-teste não integram esses 67 envios. As bases variam conforme a pergunta ou o item da grade.

O instrumento aplicado possui três perguntas abertas: Q17 sobre aprendizagem, Q18 sobre benefícios e Q19 sobre dificuldades/riscos. A análise lexical complementar se concentra em Q18 e Q19. Conta-se um termo uma vez por texto, após normalização. Frequência de palavra e interpretação temática são procedimentos diferentes.

A etapa docente foi planejada com roteiro de grupo focal, mas o material analisado contém três respostas escritas individuais. O pacote não apresenta os registros como transcrição de uma sessão coletiva. A integração é temática e não constitui pareamento ou correlação estatística entre estudantes e professores.

## Reprodução das contagens

O script utiliza apenas a biblioteca padrão do Python 3. O CSV original é mantido em ambiente privado. Para reproduzir os agregados, execute a partir da pasta principal:

```bash
python analise/recalcular.py --csv /caminho/privado/survey67.csv --saida resultados_recalculados
```

O script confere a quantidade de 67 envios e 51 respostas elegíveis e gera `statistics.json`. Ele não publica as respostas abertas. Não utilize uma exportação diferente de 71 linhas como se fosse o mesmo recorte.

## Confidencialidade

A versão pública contém instrumentos em branco, procedimentos e resultados agregados. Não contém o CSV bruto, horários individuais, documentos preenchidos pelos professores ou transcrições identificáveis. A eventual divulgação de outros materiais exige revisão das condições de consentimento e de identificação dos participantes.

## Uso de inteligência artificial

O ChatGPT apoiou a preparação das rotinas, a sistematização preliminar dos códigos, a redação e as figuras. Os resultados quantitativos e lexicais decorrem das operações executadas sobre o CSV. O apoio de IA não constitui coleta adicional ou validação independente. A responsabilidade científica permanece com os autores.

## Como criar o repositório e atualizar o artigo

1. Entre na sua conta em `https://github.com` e abra **New repository / Novo repositório**.
2. Selecione sua conta como proprietário e use o nome **survey-llms-estudantes-professores**.
3. Defina a descrição: **Instrumentos e resultados agregados de um survey sobre LLMs no ensino de Engenharia de Software**. Escolha **Public** para que os leitores do artigo consigam acessar.
4. Crie o repositório. Extraia este ZIP no computador e abra a pasta `survey-llms-estudantes-professores`.
5. Na página do repositório, use **Add file → Upload files** e envie o conteúdo extraído, mantendo as pastas. Confirme com **Commit changes**. Em um repositório vazio, o GitHub também pode oferecer o atalho para enviar um arquivo existente.
6. Abra o endereço final e confira o README e os dois instrumentos. Copie a URL efetiva.
7. No artigo, substitua `SEU-USUARIO` pelo seu nome real de usuário. No README, atualize também o endereço-modelo.
8. Depois de conferir o acesso público, retire do artigo a frase sobre endereço provisório e ajuste a redação para: **O pacote de materiais do estudo está disponível em [URL real]. Ele reúne o questionário do survey, o roteiro planejado para o grupo focal, as regras de processamento e resultados agregados.**

As etapas de criação e envio de arquivos podem ser consultadas na documentação oficial:

- https://docs.github.com/pt/repositories/creating-and-managing-repositories/creating-a-new-repository
- https://docs.github.com/pt/repositories/working-with-files/managing-files/adding-a-file-to-a-repository
