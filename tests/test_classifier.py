import pytest
from src.text import clean_text
from src.model import build_pipeline, predict_text
from src.generate_data import generate
def test_clean_text():
    assert clean_text("  Não CONSIGO Acessar!!! ") == "nao consigo acessar"
def test_empty_input():
    with pytest.raises(ValueError): clean_text("   ")
def test_generate_balanced():
    rows=generate(10); assert len(rows)==50
    from collections import Counter; assert set(Counter(r["categoria"] for r in rows).values())=={10}
def test_predict_minimal():
    X=["esqueci minha senha","não consigo login","internet caiu","wifi desconecta","impressora atolada","toner acabou"]
    y=["acesso_senha","acesso_senha","rede","rede","impressora","impressora"]
    m=build_pipeline(); m.fit(X,y)
    cat,conf=predict_text(m,"preciso redefinir minha senha")
    assert cat=="acesso_senha" and 0<conf<=1
def test_predict_empty_raises():
    m=build_pipeline(); m.fit(["senha esquecida","rede caiu"],["acesso_senha","rede"])
    with pytest.raises(ValueError): predict_text(m,"")
