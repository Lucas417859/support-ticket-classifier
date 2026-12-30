# Support Ticket Classifier — classificação de chamados de suporte

Projeto de estudo/portfólio de **Lucas Vieira Sousa** (graduando em Engenharia de
Software — UMC; estagiário de Desenvolvimento de Sistemas), desenvolvido com
apoio de IA e revisado/testado localmente. **Todos os dados são fictícios**,
gerados por script com seed fixa — nenhum dado real de empresa é usado.

## Problema
Equipes de suporte recebem chamados em texto livre e precisam triá-los para a
fila certa. Este projeto classifica a descrição de um chamado em 5 categorias:
`acesso_senha`, `hardware`, `rede`, `software` e `impressora`, retornando também
a confiança da predição — útil como sugestão de triagem, não como decisão final.

## Funcionalidades
- Geração reprodutível de dataset fictício em português (250 chamados, 50/categoria)
- Limpeza de texto (minúsculas, remoção de acentos/pontuação)
- Treino com split estratificado (75% treino / 25% teste) e avaliação completa
- CLI para gerar dados, treinar/avaliar e classificar texto novo
- Modelo salvo com joblib em `artifacts/` (não versionado; gere com o comando de treino)

## Stack e escolha do modelo
Python, scikit-learn, pandas, numpy, joblib.
**TF-IDF (uni+bigramas) + LogisticRegression**: rápida, interpretável
(coeficientes por termo), fornece probabilidades para a confiança e funciona bem
em texto curto com dataset pequeno. O LinearSVC foi descartado porque não
fornece probabilidade nativa.

O dataset mistura frases típicas com exemplos "difíceis" de vocabulário
compartilhado entre categorias (ex.: "não consigo acessar o sistema porque a
conexão caiu" → `rede`), para a avaliação não ficar trivial.

## Estrutura
```
support-ticket-classifier/
├── data/tickets.csv          # dataset fictício versionado (250 linhas)
├── src/
│   ├── generate_data.py      # gera o dataset (seed=42)
│   ├── text.py               # limpeza de texto
│   ├── model.py              # pipeline TF-IDF + LogisticRegression
│   ├── train.py              # treino + avaliação + matriz de confusão
│   └── cli.py                # interface de linha de comando
├── tests/test_classifier.py
├── artifacts/                # modelo/métricas gerados (modelo não versionado)
├── requirements.txt
└── LICENSE (MIT)
```

## Como rodar
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

python -m src.cli generate-data   # (opcional) regenera data/tickets.csv
python -m src.cli train           # treina, avalia e salva artifacts/model.joblib
python -m src.cli classify "minha senha expirou e não consigo entrar no sistema"
python -m pytest tests -q         # requer: pip install pytest
```

## Saídas reais (execução local)
Treino/avaliação sobre o dataset fictício (187 treino / 63 teste):
```
accuracy: 0.9841   macro F1: 0.9839
acesso_senha  P=1.000 R=1.000 F1=1.000
hardware      P=1.000 R=1.000 F1=1.000
impressora    P=0.929 R=1.000 F1=0.963
rede          P=1.000 R=1.000 F1=1.000
software      P=1.000 R=0.917 F1=0.957
```
Matriz de confusão: único erro foi 1 chamado de `software` classificado como
`impressora` (arquivo completo gerado em `artifacts/confusion_matrix.csv`).

Classificações de exemplo:
```
$ python -m src.cli classify "minha senha expirou e não consigo entrar no sistema"
categoria: acesso_senha (confiança: 96.0%)
$ python -m src.cli classify "a impressora está com papel atolado de novo"
categoria: impressora (confiança: 82.0%)
$ python -m src.cli classify "o wifi cai toda hora na sala de reunião"
categoria: rede (confiança: 77.0%)
$ python -m src.cli classify "o excel fecha sozinho ao abrir a planilha"
categoria: software (confiança: 76.1%)
$ python -m src.cli classify "o notebook está superaquecendo e desligando"
categoria: hardware (confiança: 86.5%)
```
Testes: `5 passed` (limpeza de texto, entrada vazia, dataset balanceado,
predição em dataset mínimo).

## Limitações (honestas)
- Dataset **fictício e pequeno** (250 frases geradas por templates): a acurácia
  de 98,4% **não** representa desempenho em chamados reais, que têm gírias,
  erros de digitação, contextos mistos e categorias ambíguas.
- Templates repetidos entre treino e teste inflam as métricas, mesmo com os
  exemplos difíceis.
- Sem tratamento de chamados fora das 5 categorias (não há classe "outros"
  nem limiar de confiança para encaminhar a um humano).

## Próximos passos
- Coletar/anotar chamados reais anonimizados e reavaliar
- Validação cruzada e comparação com LinearSVC/Naive Bayes
- Limiar de confiança com fila de revisão humana
- API simples (FastAPI) e integração com formulário (ex.: Power Apps)

## Aprendizados
Pipeline de NLP clássico de ponta a ponta: normalização de texto em português,
TF-IDF com bigramas, split estratificado, métricas por classe e leitura da
matriz de confusão para entender *onde* o modelo erra — além de documentar
limitações em vez de só exibir a acurácia.
