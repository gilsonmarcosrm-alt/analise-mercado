"""Transforma os roteiros (<ativo>.txt) do dia em MP3 e monta a página com os botões.
Uso: python audio_pagina.py [AAAA-MM-DD]
"""
import asyncio, sys, datetime as dt, html
from pathlib import Path


VOZ = "pt-BR-FranciscaNeural"
ORDEM = [("ouro", "Ouro"), ("prata", "Prata"), ("bitcoin", "Bitcoin"),
         ("dolar", "Dólar"), ("iene", "Iene"), ("real", "Real")]
RAIZ = Path(__file__).parent


async def gerar(txt: Path):
    import edge_tts
    mp3 = txt.with_suffix(".mp3")
    if mp3.exists() and mp3.stat().st_mtime >= txt.stat().st_mtime:
        return
    await edge_tts.Communicate(txt.read_text(encoding="utf-8"), VOZ, rate="-15%").save(str(mp3))


def pagina(dia: str, pasta: Path):
    botoes = []
    # 21/12/2026 (Gilson): dois relatorios por ativo: abertura (<ativo>.txt) e fechamento (<ativo>_fechamento.txt)
    for chave, nome in ORDEM:
        partes = []
        for arq, rot in ((chave, "Abertura"), (f"{chave}_fechamento", "Fechamento")):
            mp3, txt = pasta / f"{arq}.mp3", pasta / f"{arq}.txt"
            if mp3.exists():
                partes.append(f'<p class="rot">{rot}</p><audio controls preload="none" src="{dia}/{arq}.mp3"></audio>')
            elif txt.exists():  # sem MP3: o aparelho le o texto em voz alta
                t = html.escape(txt.read_text(encoding="utf-8"))
                partes.append(f'<p class="rot">{rot}</p><button onclick="falar(this)">▶ Ouvir</button><pre hidden>{t}</pre>')
            else:
                partes.append(f'<p class="rot off">{rot}: ainda não saiu</p>')
        if (pasta / f"{chave}.txt").exists() or chave in ("ouro", "prata", "bitcoin"):
            botoes.append(f'<section><h2>{nome}</h2>{"".join(partes)}</section>')
    doc = f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Análise Diária de Mercado</title>
<style>
body{{margin:0;font:18px system-ui,sans-serif;background:#0d1117;color:#e6edf3}}
main{{max-width:560px;margin:auto;padding:24px 16px}}
h1{{font-size:22px;margin:0 0 4px}} .dia{{color:#8b949e;margin:0 0 20px}}
section{{background:#161b22;border:1px solid #30363d;border-radius:12px;padding:14px 16px;margin:0 0 12px}}
h2{{font-size:19px;margin:0 0 8px}} audio{{width:100%}} .off{{opacity:.5}} .rot{{margin:8px 0 4px;color:#8b949e;font-size:15px}}
button{{font:inherit;padding:10px 18px;border-radius:8px;border:0;background:#238636;color:#fff}}
footer{{color:#8b949e;font-size:14px;margin-top:20px}}
</style></head><body><main>
<h1>Relatório diário de mercado</h1><p class="dia">{html.escape(dia)}</p>
{''.join(botoes)}
<script>function falar(b){{speechSynthesis.cancel();const u=new SpeechSynthesisUtterance(b.nextElementSibling.textContent);u.lang="pt-BR";u.rate=.95;speechSynthesis.speak(u)}}</script>
<footer>Estudo, não recomendação de compra ou venda.</footer>
</main></body></html>"""
    (RAIZ / "index.html").write_text(doc, encoding="utf-8")


if __name__ == "__main__":
    dia = sys.argv[1] if len(sys.argv) > 1 else dt.date.today().isoformat()
    pasta = RAIZ / dia
    for txt in sorted(pasta.glob("*.txt")):  # um por vez
        try:
            asyncio.run(gerar(txt))
        except Exception as e:  # sem internet para a voz: a página lê o texto
            print("sem mp3:", txt.name, e)
    pagina(dia, pasta)
    print("ok", RAIZ / "index.html")
