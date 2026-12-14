# Media Composer 24.12.7 (Windows): export H.264 e marca d'água em matte key pela API gRPC — sete medidas

- Programa e versão: Avid Media Composer Ultimate 2024.12.7.59610 (Panel SDK 26.7)   - Sistema: Windows 11 Pro 10.0.26300, 1 monitor 1920×1080
- Confiança: confirmado (cada item medido 1× a 3× num projeto 1080p/24 real; resultado conferido por ffprobe e pela foto do monitor) — nada disto passou ainda pelo laboratório com mídia sintética
- Crédito: @marcelodaros
- Como reproduzir: projeto 1080p/24 com uma sequência longa (~1h40, V1-8, A1-23); um PNG 1920×1080 RGBA com texto
  branco a ~35 % de alpha (o laboratório pode gerá-lo: `color=white` + máscara do `drawtext` em `alphamerge`); a API em
  `[::1]:9100` (cliente `cicloassist.avid.mcapi`). Os passos de cada item estão abaixo.

O fluxo inteiro: duplicar a sequência → importar a marca como matte key → V9 nova → IN/OUT de ponta a ponta → patch
V1→V9 → Overwrite → ligar todas as trilhas → `ExportFile` com um preset H.264 instalado por `LoadSetting`. Só três gestos
precisaram do piloto (patch, ligar/desligar trilha, Ctrl+A na timeline); o resto foi API.

## O que se viu e o que se mediu

### 1. `SetPosition`: o campo `timecode` é IGNORADO; o `offset` funciona
`SetPosition(mob_id, timecode="02:42:50:18")` responde `Completed` e a agulha NÃO anda (`GetViewerMobs` lê o mesmo
quadro, conferido 2×). `SetPosition(mob_id, offset=N)` (N = quadros desde o início da sequência, base 0) leva a agulha
ao quadro exato: `offset=85170` → `01:59:08:18` / `current_frame 85170`, 6 de 6. O banco dizia que o `SetPosition` não
existe no 2025.6 e existe no 25.12; aqui (24.12.7) ele existe, mas só pelo `offset`.
Último quadro de uma sequência de 148.099 quadros: `Go to End` (6103) para em 148099 (um depois do último);
`Step Backward 1 Frame` (6208) → 148098, e aí `Mark OUT` (6210).

### 2. Matte key de PNG: o alpha tem de entrar INVERTIDO
PNG RGBA comum (texto branco, alpha 0 fora do texto). Com o preset de import em `iInvertAlpha FALSE` e
`_ATN_IMPORT_IM_INVERT_ALPHA 0`, o clipe entra como "Matte Key: … (With Alpha)", mas o resultado é a tela TODA BRANCA
com o texto vazado (o editor viu no export; o monitor Source mostra o matte sobre BRANCO). Com os dois ligados (o
padrão do preset "Untitled" de fábrica), o Source mostra o matte sobre PRETO e o export sai certo: a imagem com o texto
translúcido por cima. ⇒ convenção do Avid: o alpha do PNG "normal" pede o invert ligado. (Medido nos dois sentidos.)
Efeito colateral útil: a marca invertida derrubou o bitrate do H.264 de ~7,9 para ~0,8 Mbps (quadro branco liso) —
bitrate muito baixo num export com marca é um sinal de matte invertido.

### 3. Duração do still importado: `_ATN_IMPORT_IM_SFI_DURATION`, não `iDuration`
Preset de import criado por `LoadSetting` (cópia do bloco `IMst` do "Untitled", envelope com `<AvClass id="SETG"/>`).
Trocando só `iDuration` para 6300: o still entrou com 30 s (o valor antigo). Trocando também o atributo
`_ATN_IMPORT_IM_SFI_DURATION` (no `attrList`, em segundos) para 6300: entrou com `1:45:00:00`. O `LoadSetting` de
preset de IMPORT funciona igual ao de export (antes o banco só tinha medido export).

### 4. Primeiro import de still num projeto HD: aviso modal "NTSC & PAL"
"This operation requires you to select a SD format for this project. Please choose between NTSC & PAL. Note: This
selection will be set permanently in this project." [NTSC] [PAL] — janela "Avid Media Composer", 424×143, modal.
Enquanto aberta, o `ImportFile` não volta (estourou 120 s) e a API fica muda. É DECISÃO (permanente no projeto): a
pessoa respondeu; depois disso os imports seguintes não perguntaram mais. Candidata ao catálogo de avisos como
`decisao`.

### 5. Preset de export H.264 (MP4) por `LoadSetting`, com a taxa trocada
Partindo de um preset MP4/AVC do perfil do usuário (bloco `EXst` do `<perfil> Settings.xml`): o descritor ativo é o de
índice `AMAFI_EXPORT` (aqui 2) — `AMAFI_2VidoEncoding` com
`descriptor.subdescriptors.0.avcsubdescriptor.avcaveragebitrate` = 8000000 (CBR) e `AMAFI_2AudioCodec` AAC 2 canais
320000. O preset estava em `"descriptor.samplerate":"24000//1001"` numa sequência 24p; trocando as ocorrências
`"value":"24000//1001","type":"Rational"` por `"24//1"` (o `iSeqFrameRate` 24.0 e o `ATN_ES_SEQ_FRAME_RATE` já eram 24),
o `ExportFile` gerou um MP4 a **24/1 exato**: 148.099 quadros em 6170,79 s, H.264 Main 1920×1080, 7,68 Mbps de vídeo,
AAC LC 48 kHz estéreo 320 kbps, tag de timecode = início da sequência. O mesmo de antes, agora em MP4/H.264 (no banco só
havia MXF DNxHR). Render de 1h42 em ~32 min. O fim do export = a janela de progresso "AvidMediaComposer" (402×125)
sumir e o arquivo parar de crescer.
⚠️ O preset tem `iUseMarks` e `iUseEnabledTracks` TRUE: exporta só entre as marcas e só as trilhas LIGADAS. Depois de
deixar só a V9 ligada para o Overwrite, é preciso religar todas (Ctrl+A com o foco na timeline) antes do export — senão
sai só a marca, sem imagem nem som.

### 6. Comandos `DoCommand` que funcionaram nesta build
`1802` New Video Track (cria V9 na sequência do Record ativo) · `6102`/`6103` Go to Start/End · `6208` Step Backward ·
`6209`/`6210` Mark IN/OUT (no monitor ativo — `MakeViewerActive` existe e funciona aqui) · `6214` Clear Both Marks ·
`6216` Overwrite · `1030` Undo · `1808` Avid Titler+ (abre o Titler+ e cria o efeito na trilha ligada, entre as marcas).
Não há comando de "selecionar todas as trilhas" na lista (725 comandos); Ctrl+A com o foco na timeline faz isso.
`GetMobTrackInfo` → `track_info_list` lê `selected` (trilha ligada) e `monitored` (só a trilha onde está o ícone de
monitor: na sequência original, só a V8; depois de criar a V9, só a V9).

### 7. Gestos de trilha (piloto) e uma armadilha
- Patch: arrastar o botão da V1 do Source até o botão da V9 do Record (no painel de trilhas) funcionou 2 de 2.
- O clique no quadradinho de MONITOR de uma trilha ALTERNA: clicar na V9 já monitorada desligou a monitoração de todas
  as trilhas de vídeo (`monitored` falso em todas); outro clique religou. Conferir pela API, não pela foto.
- O primeiro clique no seletor de trilha logo depois do arrasto do patch não pegou (1×); o segundo pegou.
- `DuplicateBinItems` com `mob_id` como texto solto: `Completed` sem fazer nada (o banco já sabia); com `[mob_id]`, a
  cópia nasce "<nome>.Copy.0N"; `SetMobInfo(Name)` renomeia.

### (Titler+ pela interface: o que travou)
O Titler+ aberto pelo `DoCommand 1808` aceita texto digitado na caixa do monitor e muda Size/Bold pela janela "Avid
Titler+" — MAS o teclado só vai para o campo numérico se a janela do Titler+ for trazida à frente ANTES do clique; sem
isso o número digitado substitui o TEXTO selecionado no monitor. Os botões "Align H./V." centralizaram o texto DENTRO
de uma caixa mais larga que o quadro e o jogaram para fora (desfeito pelo Undo). Não se achou como entrar na edição de
uma linha só (clique e duplo clique não abriram o cursor). Fica como investigação aberta.

## O que não se mediu
- Nada disto foi reproduzido com mídia sintética do laboratório; MC 2024.6, 25.x e macOS não foram tentados.
- O valor máximo aceito em `_ATN_IMPORT_IM_SFI_DURATION` (6300 s passou).
- Se o `SetPosition(timecode=…)` funciona em outro formato de TC (com `;`, ou relativo ao início = "00:…").
- O bitrate real em trechos claros e com movimento (a média do filme deu 7,68 Mbps para 8 pedidos).
