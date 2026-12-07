# Premiere 26.0.2: a API não escolhe o ângulo da multicâmera na timeline — contorno com a navalha do QE e o `SelectedTrackIndex` no .prproj; corte de câmera automático pela fala

- Programa e versão: Adobe Premiere Pro 26.0.2          - Sistema: macOS 27.2 (Apple Silicon)
- Confiança: confirmado neste ambiente, em MATERIAL REAL de trabalho (programa conversado, 3 vozes em microfones de mesa, multicâmera de 4 ângulos, 44 pedaços), não em mídia sintética. Falta reproduzir no laboratório.
- Como reproduzir: uma multicâmera sintética de 4 ângulos (cada ângulo com o número da câmera queimado na imagem, receita de multicâmera do laboratório) numa sequência; pela ponte: navalha na V1, salvar, fechar, trocar o `SelectedTrackIndex` de cada pedaço no `.prproj`, reabrir e exportar um quadro de cada pedaço.

## O que se viu

### 1. Não há verbo de API para escolher o ângulo
- QE `trackItem.setMulticam(x)`: aceita só 0, 1 ou `true` (devolve `false`). Com 3 → "Invalid parameter"; com string → "Illegal Parameter type"; sem argumento → "Not Enough Parameters". É o liga/desliga da multicâmera do item, não a escolha do ângulo (depois das chamadas o item continuou com `multicamEnabled = true`).
- `canDoMulticam()` devolveu `false` num item que JÁ é multicâmera.
- O `TrackItem` do DOM não tem nada de multicâmera (métodos: getLinkedItems, getMGTComponent, getSpeed, isAdjustmentLayer, isMGT, isSelected, isSpeedReversed, move, remove, setSelected).
- O QE expõe as propriedades `multicamEnabled` e `switchSources` — `switchSources`/`setSwitchSources` não testados.

### 2. No QE, `track.getItemAt(i)` conta os VÃOS
- Com o primeiro clipe da V1 em 01:00:00:00, o item 0 é `type == "Empty"` (o vão) e o último também; chamar `setMulticam` no vão dá "Invalid parameter".

### 3. O contorno que funcionou
1. Navalha do QE só na V1: `qe.project.getActiveSequence().getVideoTrackAt(0).razor("HH:MM:SS:FF")` — 43 cortes de uma vez, todos no quadro pedido (lidos de volta pelo DOM, `clip.start`); o som da multicâmera nas trilhas de áudio ficou inteiro (1 clipe por trilha).
2. `app.project.save()` e `app.project.closeDocument(0, 0)`.
3. No `.prproj` (gzip de XML): cada pedaço tem o SEU `VideoClip` (`VideoClipTrackItem › ClipTrackItem › SubClip › Clip`), com `<IsMulticam>true</IsMulticam>` e `<SelectedTrackIndex>n</SelectedTrackIndex>`. **`n` é o ângulo, base 0, na ordem das trilhas de vídeo da sequência multicâmera (0 = V1).** Trocar só esse número no texto (sem reescrever o XML) e regravar em gzip.
4. Reabrir: o Premiere abre sem aviso e cada pedaço mostra o ângulo escrito.

### 4. Corte de câmera automático pela fala (o método, fora do NLE)
- Energia RMS de 50 ms de cada microfone, nivelada pela voz do próprio dono (média do nível durante as palavras dele, da transcrição com falantes).
- Vazamento descontado: um microfone só conta como fala do dono se estiver ≥ 4 dB acima do que o vazamento dos outros explicaria (matriz de vazamento medida pelas mesmas palavras; num caso, a voz vizinha chegava só 7 dB abaixo da do dono).
- Onde os microfones não decidem, vale o falante da palavra na transcrição.
- Regras: fala sobreposta sustentada ≥ 1 s → plano geral; plano mínimo 2 s; moda numa janela de 1,2 s; o corte entra 6 quadros antes da fala; silêncio segura a câmera.

## O que se mediu (o número, o quadro)
- 17,5 min, 44 planos (15 / 12 / 11 nas câmeras individuais, 6 no geral = 21 s).
- 95,4 % das palavras da transcrição no plano de quem fala; 3,4 % no geral; 1,2 % noutra câmera; nenhum turno ≥ 2 s majoritariamente na câmera errada.
- Na imagem: `exportFramePNG` do meio de cada pedaço comparado (64×36, cinza, diferença média) com as 4 fontes → 43/44 no ângulo escrito. O 44º caía depois do fim do vídeo das câmeras (o áudio era 5 s mais longo): a sequência mostrava o que estava por baixo, não um erro do método.

## O que não se mediu
- Mídia sintética; Windows; outras versões (25.x, 26.5, 27).
- Se o atalho de câmera (1–9) com a agulha parada sobre o item faz o mesmo (seria pela tela).
- `switchSources` do QE.
- Editar o `.prproj` com o projeto ABERTO no Premiere (aqui sempre fechado antes).
