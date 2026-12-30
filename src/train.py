import argparse, json
from pathlib import Path
import joblib, pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from .model import build_pipeline
def load(path):
    df=pd.read_csv(path)
    if not {"texto","categoria"}.issubset(df.columns): raise ValueError("CSV precisa de colunas texto,categoria")
    return df.dropna(subset=["texto","categoria"])
def train(data="data/tickets.csv", out="artifacts/model.joblib", test_size=0.25, seed=42):
    df=load(data)
    Xtr,Xte,ytr,yte=train_test_split(df["texto"],df["categoria"],test_size=test_size,random_state=seed,stratify=df["categoria"])
    model=build_pipeline(); model.fit(Xtr,ytr); pred=model.predict(Xte)
    labels=sorted(df["categoria"].unique())
    report=classification_report(yte,pred,labels=labels,output_dict=True,zero_division=0)
    metrics={"accuracy":round(float(accuracy_score(yte,pred)),4),
             "macro_f1":round(float(report["macro avg"]["f1-score"]),4),
             "n_train":int(len(Xtr)),"n_test":int(len(Xte)),
             "por_classe":{k:{m:round(float(report[k][m]),4) for m in ("precision","recall","f1-score")} for k in labels}}
    Path(out).parent.mkdir(parents=True,exist_ok=True); joblib.dump(model,out)
    cm=pd.DataFrame(confusion_matrix(yte,pred,labels=labels),index=labels,columns=labels)
    cm.to_csv(Path(out).parent/"confusion_matrix.csv")
    (Path(out).parent/"metrics.json").write_text(json.dumps(metrics,ensure_ascii=False,indent=2),encoding="utf-8")
    print(json.dumps(metrics,ensure_ascii=False,indent=2))
    print("\nMatriz de confusão (linhas=real, colunas=previsto):"); print(cm.to_string())
    print(f"\nModelo salvo em {out}")
    return metrics
if __name__=="__main__":
    a=argparse.ArgumentParser(description="Treina o classificador"); a.add_argument("--data",default="data/tickets.csv"); a.add_argument("--out",default="artifacts/model.joblib")
    args=a.parse_args(); train(args.data,args.out)
