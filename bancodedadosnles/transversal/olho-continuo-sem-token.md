# O olho contínuo do piloto: captura, mudança e OCR do sistema, sem token

Pesquisa de 2026-12-24 (nenhum código no `piloto/`). Proposta, desenho e sondas:
`2 ATIVOS/_CICLO ASSIST/docs/plano/2026-12-24-piloto-ao-vivo/`.

| o quê | macOS (M4 16 GB, 15.6.1) | Windows |
|---|---|---|
| feed da tela | ScreenCaptureKit, 1920×1080: 252 quadros em 8 s (30 fps pedidos), 2,4 % de um núcleo no processo (sem contar o serviço do sistema) — `confirmado` | `CopyFromScreen` (GDI), 1920×1080: 21 ms por foto, 15 fotos — `confirmado` (Win 11 26300, 2026-12-24); fluxo contínuo `pendente` (Windows.Graphics.Capture) |
| comparar com o quadro anterior | 0,7 ms (1 ponto a cada 8 px) — `confirmado` | `pendente` |
| OCR do sistema com posição | Vision `accurate`, aquecido: diálogo 25–70 ms, tela inteira 230–260 ms; `fast` 4–40 ms com mais erro — `confirmado` em fotos do MC | `Windows.Media.Ocr` (en-US), pelo PowerShell 5.1: diálogo a 2× 13,5 ms de mediana (máx. 61), tela inteira 35 ms na Select Project e 46 ms com projeto aberto (máx. 55) — `confirmado` (2026-12-24) |

- O MC (Qt sem acessibilidade) FICA legível assim: menus, bins e "Don't warn me again" saíram com a posição.
- ⭐ **Ampliar 2× antes de ler** (`confirmado`, 2026-12-24): a 1× "Leave" (298×215) saía ilegível, "OK" virava "Or" e "Quit"/"Continue" vinham
  colados; a 2× os três saem certos. O Vision às vezes devolve "ОK" com O CIRÍLICO: normalizar antes de comparar.
- ⭐ P1 em 2.342 fotos guardadas (MC 2024.6/25.x e Premiere): 79 botões apontados, 0 errados, 4 silêncios em avisos conhecidos. Regra: corpo do
  aviso nos dois sentidos + rótulo + geometria. Janela 41 ms, tela inteira 308 ms e ~1 núcleo: ler só quando a tela muda.
- ⛔ **A foto sozinha se engana:** `vigia_comum.reconhecer` casou "Effect does not apply" com "Leave the application?" (diálogos Qt escuros,
  pequenos e parecidos; escala 1,23). ✅ Corrigido em 2026-12-24
  sem texto: além da média, a CORRELAÇÃO do desenho (imagem − imagem borrada, 12 px) ≥ 0,85. Medido em 619 fotos: mesmo aviso 0,97–1,00
  (também a 80 % e 125 %), aquele engano 0,63, outros pares ≤ 0,32; aviso quase todo variável (log do AAF) pede limite próprio (0,45).
  ⚠️ O limite depende do REDIMENSIONAMENTO: no Ciclo Assist (`avid/avisos.py`, vizinho mais próximo) o mesmo aviso cai a 0,80 e o engano a 0,44 ⇒
  0,65 lá, 0,85 no piloto. Medir antes de copiar o número.
- ⭐ P2 no Windows, nas 20 fotos do catálogo: 12 botões apontados, 0 errados, os mesmos 12 do Mac. ⛔ O OCR do Windows lê "OK" como "0K" (zero): sem
  normalizar, 10 e dois silêncios. Tempo só do reconhecimento (converter e ampliar a foto ficam fora).
- ⭐ **P3, em sombra no Windows** (`confirmado`, MC 24.6, 2026-12-24; o app pilotando, o olho só lendo): 3 avisos em 3 no ponto certo, 0 a mais. Mas a
  leitura fica pronta 0,3–1,5 s DEPOIS de o app responder pela foto da janela (`PrintWindow`, que ainda vale coberta). ⇒ para aviso conhecido,
  a foto; o texto serve para dizer o que está escrito no DESCONHECIDO. Dois monitores: ~55 % de um núcleo, 370 MB.
- ⛔ Ler TODOS os monitores, em pixels reais (`EnumDisplayMonitors` + `SetThreadDpiAwarenessContext(-4)`): só com o principal, os avisos do MC abriram no
  2º e o olho não viu nada, calado. ⚠️ A tela inteira traz o texto de qualquer programa: limitar à janela do app pilotado.
- O aviso de licença do MC tem mais de uma frase: "…within the next two days…" e "In order to continue, you must connect to the internet to maintain
  your license. [OK] [Go to Avid Support]" (626×120). Casar por texto pede uma entrada por variante.
- ⛔ O texto não vê botão sem rótulo (o × do Premiere) nem barra de progresso vazia: esses ficam com a foto.
- ⚠️ A 1ª chamada do Vision levou 6,8 s (carga): aquecer antes de depender dela.
- ⚠️ `presentationTimeStamp` do ScreenCaptureKit não serve para medir o atraso contra o relógio de agora (deu negativo).

- ⛔ **Cursor desenhado pelo app (overlay) tem de nascer ANTES do 1º clique** (Ciclo Assist, Windows, 2026-12-24, `confirmado`): desenhado na hora, levava
  5,7 s; o clique saía aos 2 s e a animação tocava depois, sobre outra tela. Regra: aquecer ao começar a operação, desenhar uma vez por
  processo, andar pelo relógio (pular quadro, não atrasar) e DESCARTAR o gesto cujo clique já saiu. Mac: `pendente`.
