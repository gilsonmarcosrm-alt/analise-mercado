# ★ 01. ANÁLISE DIÁRIA DE MERCADO (prioridade máxima)

Todo dia: um áudio por ativo (ouro, prata, bitcoin, dólar, iene, real) que começa com "Gilson, resumo técnico do dia".

## Rotina do dia (seguir nesta ordem)
1. RAM: `C:\Users\Particular\ProtocoloFoco\checar-ram.ps1 -MB 150`. Se der AGENDAR, usar `agendar.ps1` (regra inquebrável).
2. `python tecnico.py` → `AAAA-MM-DD\tecnico.json` (sinal em 1h, 5h, diário, semanal, mensal + RSI + níveis).
3. Notícias: calendário de 2 e 3 estrelas (Investing/ForexFactory), resultado vs previsão, Fed/juros, inflação, emprego; por ativo: CoinDesk (bitcoin), BCB/Copom e fiscal (real), BoJ (iene). Conferir em mais de uma fonte; números que não batem = dizer "aproximado".
4. Escrever `AAAA-MM-DD\<ativo>.txt` (modelo: `2026-12-10\ouro.txt`). Partes: sentimento do dia → por quê (notícias) → técnico por tempo gráfico → esticado? → níveis → cenário de alta e de baixa com gatilho → frase-resumo → próxima notícia forte (horário de Brasília) → "Isto é estudo, não recomendação".
5. Placar: abrir o roteiro de ontem e dizer em 1 frase se a leitura bateu.
6. `python audio_pagina.py` → MP3 + `index.html` com os 6 botões.

## Regras
- Linguagem simples, números falados por extenso, sem jargão. Gráfico de 5 horas EXISTE (Investing) — manter.
- Voz: `pt-BR-FranciscaNeural` (mesma da Cortana).
- Nada de ordem em conta real. Só estudo.

## Como roda
- Tarefa agendada no app Claude do PC: "analise-diaria-mercado", 07:00 seg-sex, Sonnet 5.5. Nuvem desistida em 10/12 (claude.ai não conectou o GitHub).

## Pendente (decisão do Gilson)

- Link único para celular, notebook e PC do trabalho (depende da escolha acima).
- Áudio no Telegram de manhã (opcional).

## 21/12/2026 (Gilson): abertura e fechamento
- Dois relatórios por dia útil, só ouro, prata e bitcoin por enquanto: ABERTURA 07:00 (tarefa analise-diaria-mercado, <ativo>.txt) e FECHAMENTO 18:00 (tarefa analise-fechamento-mercado, <ativo>_fechamento.txt, confere o palpite da abertura).
- Sem falar o nome do Gilson; voz Francisca mais lenta (-15%). Leitura de tendência, fluxo, acumulação e distribuição.
- A página (index.html) mostra Abertura e Fechamento por ativo; é aberta pelo botão 'Resumo do dia' do painel do PC e do app do celular.
- Restauração: *_antes_fechamento_20261221.*
