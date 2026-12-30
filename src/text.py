import re, unicodedata
def clean_text(text: str) -> str:
    """Normaliza texto: minúsculas, sem acentos/pontuação, espaços únicos."""
    if text is None or not str(text).strip():
        raise ValueError("texto vazio: informe a descrição do chamado")
    t = unicodedata.normalize("NFKD", str(text).lower())
    t = "".join(c for c in t if not unicodedata.combining(c))
    t = re.sub(r"[^a-z0-9\s]", " ", t)
    return re.sub(r"\s+", " ", t).strip()
