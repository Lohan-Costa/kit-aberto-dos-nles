# Windows 11: laboratório B01–B06 no Resolve Studio 21.0.1 e no Premiere 26.3, import pela API no MC 2024.12.7 — e o Python 3.14 que derruba a API do Resolve

- Programa e versão: DaVinci Resolve Studio 21.0.1.11 · Adobe Premiere Pro 26.3.0.93 · Avid Media Composer Ultimate
  2024.12.7 (SDK `PanelSDK_26.7`)
- Sistema: Windows 11 Pro 10.0.26300, AMD Ryzen 9 (x64), NVIDIA RTX 4070, 1 monitor 1920×1080 · ffmpeg build gyan.dev
  2026-03-22 · Python 3.14.6 (padrão do `py`) e 3.13.5
- Confiança: confirmado (1 rodada por caso, nesta máquina), salvo onde está marcado `inferido` ou `pendente`
- Crédito: @marcelodaros
- Como reproduzir: kit no commit `476494d`; `python -m lab.gerar receitas/base/<caso>.json --verificar` para B01–B06;
  - Resolve: Python **3.13** externo, `lab.bancadas.resolve` (`preparar` → `stills` → `renderizar` → `esperar_render`),
    um projeto por caso no **Local Database**; conferência com `python -m lab.bancadas.conferir`;
  - Premiere: `lab.bancadas.premiere` (ponte CEP, `PlayerDebugMode=1` no `CSXS.12` só durante a bancada), Premiere
    aberto por `Start-Process`, fechado por `app.quit()` pela ponte;
  - Media Composer: `ImportFile` pela API gRPC (`[::1]:9100`, `cicloassist/avid/mcapi.py`, Python 3.13 + grpcio 1.83.1
    + protobuf 7.36.1 + pyavb 1.4.0) e leitura da mídia OP-Atom gravada com o ffmpeg.
- Os resultados de cada bancada estão em `medidas/<caso>/` (os JSON do laboratório; caminhos da máquina trocados por
  `<home>` e `<laboratorio>`).

## O que se viu

### Resolve Studio 21.0.1.11 (Windows)

- ⛔⛔ **Python 3.14.6 derruba o processo ao importar o `DaVinciResolveScript`** (access violation em `load_dynamic`,
  ao carregar o `fusionscript.dll`). O Python 3.13.5 conecta em ~0 s, com o mesmo Resolve aberto. Nesta máquina o `py`
  padrão era o 3.14: quem segue o kit com o Python mais novo cai nisso primeiro. Mac: `pendente`.
- ⛔⛔ **B06: a mesma queda do Mac, agora no Windows.** No `sync_por_tc`, a timeline vazia + `AppendToTimeline` da
  câmera + `AddTrack("audio", "adaptive4")` fecham o Resolve.exe na hora (`0xc0000374`, corrupção de heap em `ntdll`), e
  ele deixa um dump de ~1 GB em `%APPDATA%\Blackmagic Design\DaVinci Resolve\Support\logs\` (ao reabrir, o Resolve o
  move para `logs\LogArchive\`). Só com o `AutoSyncAudio` (a 1ª metade do `sync_por_tc`) o Resolve segue vivo e o
  resultado é exato. ⇒ Sugestão: a bancada pular a parte manual do B06 no Resolve até ser trocada.
- ⚠️ **B01, OP-Atom do laboratório (V01 + A01 + A02):** entrou como UM clipe de 2 canais (pool de 6 itens, não de 8
  como no Mac 21.1), e o render mistura 1 e 2 nos dois lados. É o mesmo agrupamento do relato
  `2026-11-25-resolve-21-1-1-opatom-agrupado-l-igual-r` (Mac 21.1.1). O que muda o agrupamento (versão ou sistema):
  `pendente`.
- **Render pela API externa:** `SetCurrentRenderFormatAndCodec("mov", "ProRes422")` + `AudioCodec: "lpcm"` funciona no
  21.0.1 do Windows (`IsExportAudio: True`, renders com som). Isso preenche a célula "Win 21" da linha do render na
  `matriz-de-plataforma.md` (que tinha só Win 19 e Mac 21): o eixo parece ser a VERSÃO, não o sistema (`inferido`).
- ⚠️ Nesta máquina, a biblioteca de projetos padrão do Resolve era um PostgreSQL num servidor da rede, compartilhado.
  A bancada cria projetos na biblioteca ATUAL. Foi preciso trocar para o Local Database antes (`ProjectManager`) e
  devolver depois. Sugestão: a bancada avisar quando a biblioteca atual não for local.

### Premiere Pro 26.3.0 (Windows)

- A ponte CEP sobe ~10 s depois do `Start-Process` (sem projeto aberto). Nenhum diálogo durante a rodada.
- ⚠️ **MXF OP1a com áudio estéreo → o render sai L = R**, em todo caso com MXF (B01, B02, B04): o mesmo do Mac 25.6.5
  ("2 Mono"). O mov de 1 stream estéreo mantém L/R.
- B05: com "Scale to Frame Size" (QE `setScaleToFrameSize`) as áreas úteis são exatas. Sem ele (o padrão desta máquina),
  o clipe entra a 100 %, igual ao Mac. Não é defeito.
- Defeitos da bancada no Windows (não do Premiere):
  - os OP-Atom de áudio (A01/A02) são marcados como "recusados" mesmo importados: a comparação do caminho estranha `/`
    × `\`;
  - `abrir_premiere`/`fechar_premiere` são só do Mac (`NotImplementedError`). No Windows usei `Start-Process` para
    abrir e `app.quit()` pela ponte para fechar (< 2 s, sem diálogo).
- O OP-Atom de VÍDEO (V01) foi pulado de propósito (no Mac 25.6.5 ele trava a ponte com um diálogo). No 26.3: `pendente`.

### Media Composer Ultimate 2024.12.7 (Windows) — `ImportFile` pela API

`ImportFile(import_settings_name="Untitled", destination_video_drive="<RÓTULO> (D:)", destination_audio_drive=idem,
destination_bin=<bin absoluta>)` → "Completed" em ~2 s; o master aparece na bin em 5–11 s; a mídia vai para
`D:\Avid MediaFiles\MXF\1\` (pasta criada pelo MC). Conferi na MÍDIA GRAVADA (OP-Atom, ffmpeg):

| fonte (laboratório) | o MC | quadro e TC | som |
|---|---|---|---|
| mov ProRes 25p, 2 canais (B02) | transcodifica para DNxHD SQ; V1 A1-2 | 250/250 exatos, `01:00:59:15` | A1 = 300 Hz, A2 = 400 Hz (separados), claques exatas |
| MXF OP1a DNxHD estéreo (B02) | DNxHD SQ; V1 A1-2 | exatos | L/R separados (≠ Premiere 26.3 e Resolve 21.0.1, que dão L = R) |
| XDCAM HD 50, 8 mono (B01) | **mantém o XDCAM HD 50**; V1 A1-8 | exatos | 8 canais separados (≠ Resolve, que mistura 1 e 2) |
| WAV BWF 4 canais (B06) | A1-4 | TC `01:00:08:00`, 8,0 s | 5400/5500/5600/5700 Hz, um por canal, claques exatas |

- ⚠️ Os arquivos de áudio de um WAV importado levam o nome do clipe truncado (`B06_SOM_WAA01…`), e não só `A01…` como
  os de mov/MXF. Quem procura a mídia pelo prefixo `A0` não acha.
- A API não tem como apagar master clip nem mídia. A limpeza foi pelo piloto: ícone do item → Ctrl+A → Delete →
  marcar "master clips" e "media files" → OK → "Are you sure you want to delete media files?" → **Delete**. O foco
  nasce no Cancel, então um Enter cancela. Depois, `cicloassist.avid.abrir.fechar()` fechou o MC em 9,7 s.

### O kit no Python 3.14

- `pytest laboratorio-de-midia/tests piloto/tests` no 3.14.6: 61 passam, 6 pulam, 0 falham. Há 20 `DeprecationWarning`
  de `elem or []` (ElementTree) em `prproj_mascara.py` e `prproj_downgrade.py`. Hoje não mudam o resultado; numa versão
  futura do Python, podem mudar (`inferido`).

## O que se mediu (o número, o quadro)

| caso | Resolve 21.0.1 (Win) | Premiere 26.3 (Win) |
|---|---|---|
| B01 formatos | 25/25 stills, 5/5 renders, quadro e TC exatos; XDCAM e OP-Atom misturam 1–2 | quadro e TC exatos; MXF L = R; V01 pulado |
| B02 taxas | 8/8 (23,976 … 59,94, 29,97 DF atravessando o minuto; TC com `;`) | 8/8 exatos |
| B03 layouts de áudio | pool certo (18 arquivos); N canais → N trilhas `stereo`, render mistura tudo; só o estéreo de 1 stream mantém L/R | 12 movs (1 a 16 canais) exatos |
| B04 timecode | 6/6 (rec run, hora do dia, meia-noite, zero, DF no minuto 10, DF na meia-noite) | 6/6 |
| B05 rasters | áreas úteis iguais às do Mac; renders AJUSTADOS de 2K scope/vertical/anamórfico não se leem (reescala, limite da régua, `inferido`) | exatas com Scale to Frame Size |
| B06 som direto | manual: **queda**; `AutoSyncAudio`: `offset` 96000 (2,0 s), som de 0,005 a 6,005 s (esperado 0–6), só os canais 1–2 do BWF de 4 chegam à mistura | sync manual: câmera 2,005–12,0 s (esperado 2–12), som 0,005–8,005 s (esperado 0–8) |

## O que não se mediu

- Resolve: se o Python 3.14 também derruba no Mac; se o agrupamento do OP-Atom depende da versão ou do sistema.
- Premiere 26.3: o OP-Atom de vídeo.
- Media Composer 2024.12.7: sequência, export, AutoSync e a rodada MC → DRT → Resolve.
- Baselight: não instalado.
- A escala do Windows desta máquina não foi medida (o piloto acertou os cliques com o monitor único a 1920×1080).
