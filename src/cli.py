import argparse, sys
import joblib
from .generate_data import main as gen
from .train import train
from .model import predict_text
def main(argv=None):
    p=argparse.ArgumentParser(prog="ticket-classifier",description="Classifica chamados de suporte (dados fictícios, projeto de estudo)")
    sub=p.add_subparsers(dest="cmd",required=True)
    g=sub.add_parser("generate-data",help="gera data/tickets.csv fictício"); g.add_argument("--out",default="data/tickets.csv")
    t=sub.add_parser("train",help="treina e avalia (split estratificado)"); t.add_argument("--data",default="data/tickets.csv"); t.add_argument("--out",default="artifacts/model.joblib")
    t2=sub.add_parser("evaluate",help="alias de train: re-treina e mostra métricas"); t2.add_argument("--data",default="data/tickets.csv"); t2.add_argument("--out",default="artifacts/model.joblib")
    c=sub.add_parser("classify",help="classifica um texto novo"); c.add_argument("texto"); c.add_argument("--model",default="artifacts/model.joblib")
    args=p.parse_args(argv)
    try:
        if args.cmd=="generate-data": gen(args.out)
        elif args.cmd in ("train","evaluate"): train(args.data,args.out)
        elif args.cmd=="classify":
            model=joblib.load(args.model); cat,conf=predict_text(model,args.texto)
            print(f"categoria: {cat} (confiança: {conf:.1%})")
    except FileNotFoundError:
        print("Erro: modelo não encontrado. Rode primeiro: python -m src.cli train",file=sys.stderr); return 1
    except ValueError as e:
        print(f"Erro: {e}",file=sys.stderr); return 1
    return 0
if __name__=="__main__":
    raise SystemExit(main())
