from pathlib import Path
import csv,json,re,unicodedata,collections,statistics

import argparse
parser=argparse.ArgumentParser()
parser.add_argument('--csv',required=True,help='CSV original de 67 envios, mantido em ambiente privado')
parser.add_argument('--saida',default='resultados_recalculados')
args=parser.parse_args()
work=Path(args.saida).resolve();work.mkdir(parents=True,exist_ok=True)
source_csv=Path(args.csv)
with source_csv.open(encoding='utf-8-sig',newline='') as f:
    rows=list(csv.DictReader(f))
cols=list(rows[0]);eligible=[r for r in rows if r[cols[1]].startswith('Sim') and r[cols[2]]=='Sim' and r[cols[3]]=='Sim']
assert len(rows)==67 and len(eligible)==51
def values(i):return [r[cols[i]].strip() for r in eligible]
def contains(i,parts):
    v=[x for x in values(i) if x]
    return {'base':len(v),'counts':{p:sum(p.casefold() in x.casefold() for x in v) for p in parts}}
def ratings(i):
    v=values(i);numeric=[int(x) for x in v if re.fullmatch('[1-5]',x)]
    return {'base':len(numeric),'high':sum(x>=4 for x in numeric),'counts':dict(collections.Counter(numeric)),'median':statistics.median(numeric),'na':sum(bool(x) and not re.fullmatch('[1-5]',x) for x in v),'missing':sum(not x for x in v)}
summary={'submissions':len(rows),'eligible':len(eligible),'excluded':len(rows)-len(eligible),
 'models':contains(7,['GPT','Gemini','Claude','DeepSeek']),
 'phases':contains(10,['requisitos','implementação','testes','arquitetura','documentação']),
 'tasks':contains(11,['Compreender','realizar depuração','Aprender','Gerar código']),
 'verification':contains(13,['Leio e reviso','Executo o código','testes','documentação oficial','outro LLM']),
 'use_frequency':dict(collections.Counter(values(8))),
 'verification_frequency':dict(collections.Counter(values(12))),
 'error_experience':dict(collections.Counter(values(14))),
 'q15':{cols[i].split('[')[-1].rstrip(']'):ratings(i) for i in range(15,31)},
 'q16':{re.search(r'\[(16\.\d+)',cols[i]).group(1):ratings(i) for i in range(31,59)},
 'open_bases':{str(q):sum(bool(x.strip()) for x in values(q+42)) for q in [17,18,19]}}
def norm(s):return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn')
stop=set(norm('a o as os e de da do das dos em na no nas nos um uma uns umas para por com que se ao aos à às é são ser ter tem tenho tive meu minha meus minhas seu sua seus suas eu me mim tu você ele ela eles elas nós isso isto esse essa esses essas este esta estes estas aquele aquela um uma como mais muito muita muitos muitas menos sobre entre até sem não sim já ainda também mas ou pois porque quando quanto quais qual onde bem fazer feito faz uso usar usando utilizado utilizada utilizados utilizadas utilizar utilização ferramenta ferramentas llm llms ia engenharia software estudo estudar atividade atividades aprendizagem aprender').split())
mapping={'codigos':'codigo','respostas':'resposta','erros':'erro','explicacoes':'explicacao','conceitos':'conceito','solucoes':'solucao','problemas':'problema','duvidas':'duvida','testes':'teste','riscos':'risco','facilidade':'facilidade','facilita':'facilidade','dificuldades':'dificuldade','conhecimentos':'conhecimento','dependente':'dependencia','dependencia':'dependencia','dependencias':'dependencias_tecnicas'}
lexical={};texts=[]
for q,col in [(17,59),(18,60),(19,61)]:
    totals=collections.Counter();presence=collections.Counter()
    for i,r in enumerate(eligible,1):
        text=r[cols[col]].strip()
        if not text:continue
        if q in [18,19]:texts.append({'id':f'E{i:02d}','question':q,'text':text})
        tokens=[mapping.get(x,x) for x in re.findall(r'[a-z]+',norm(text)) if len(x)>2 and x not in stop]
        totals.update(tokens);presence.update(sorted(set(tokens)))
    lexical[str(q)]={'texts':summary['open_bases'][str(q)],'occurrences':totals.most_common(30),'response_presence':presence.most_common(30)}
summary['lexical']=lexical
(work/'statistics.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2))
# As respostas abertas não são exportadas pelo script público.
print(json.dumps(summary,ensure_ascii=False,indent=2))
