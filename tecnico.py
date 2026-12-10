"""Leitura técnica dos 6 ativos + índice do dólar.
Gera <pasta do dia>/tecnico.json com o sinal em 1h, 5h, diário, semanal e mensal.
Uso: python tecnico.py [AAAA-MM-DD]
"""
import json, sys, datetime as dt
from pathlib import Path
import pandas as pd
import yfinance as yf

ATIVOS = {
    "ouro": "GC=F", "prata": "SI=F", "bitcoin": "BTC-USD",
    "iene": "JPY=X",      # dólar/iene (sobe = dólar forte, iene fraco)
    "real": "BRL=X",      # dólar/real (sobe = dólar forte, real fraco)
    "dolar": "DX-Y.NYB",  # índice do dólar (DXY)
}
NOMES = ["venda forte", "venda", "neutro", "compra", "compra forte"]


def rsi(s, n=14):
    d = s.diff()
    up = d.clip(lower=0).ewm(alpha=1 / n, adjust=False).mean()
    dn = (-d.clip(upper=0)).ewm(alpha=1 / n, adjust=False).mean()
    return 100 - 100 / (1 + up / dn)


def sinal(close):
    close = close.dropna()
    if len(close) < 60:
        return {"sinal": "sem dados"}
    e20 = close.ewm(span=20, adjust=False).mean()
    e50 = close.ewm(span=50, adjust=False).mean()
    r = rsi(close)
    c, a, b, ri = close.iloc[-1], e20.iloc[-1], e50.iloc[-1], r.iloc[-1]
    pontos = sum([c > a, c > b, a > b, ri > 50])
    return {
        "sinal": NOMES[int(pontos)], "preco": round(float(c), 4),
        "media20": round(float(a), 4), "media50": round(float(b), 4),
        "rsi": round(float(ri), 1),
        "esticado": "para baixo" if ri < 30 else "para cima" if ri > 70 else "não",
    }


def ler(ticker):
    h1 = yf.download(ticker, period="60d", interval="1h", progress=False, auto_adjust=True)["Close"].squeeze()
    d1 = yf.download(ticker, period="10y", interval="1d", progress=False, auto_adjust=True)["Close"].squeeze()
    h5 = h1.resample("5h").last()
    w1 = d1.resample("W").last()
    m1 = d1.resample("ME").last()
    out = {k: sinal(v) for k, v in {"1h": h1, "5h": h5, "diario": d1, "semanal": w1, "mensal": m1}.items()}
    ult = d1.dropna()
    out["niveis"] = {
        "maxima_20d": round(float(ult.tail(20).max()), 4),
        "minima_20d": round(float(ult.tail(20).min()), 4),
        "media200_diaria": round(float(ult.tail(200).mean()), 4),
        "variacao_dia_pct": round(float((ult.iloc[-1] / ult.iloc[-2] - 1) * 100), 2),
    }
    return out


if __name__ == "__main__":
    dia = sys.argv[1] if len(sys.argv) > 1 else dt.date.today().isoformat()
    pasta = Path(__file__).parent / dia
    pasta.mkdir(exist_ok=True)
    res = {}
    for nome, tk in ATIVOS.items():  # um por vez, leve
        try:
            res[nome] = ler(tk)
        except Exception as e:
            res[nome] = {"erro": str(e)}
    (pasta / "tecnico.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print("ok", pasta / "tecnico.json")
