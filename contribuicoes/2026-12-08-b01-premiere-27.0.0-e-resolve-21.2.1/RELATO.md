# B01 (6 perfis) no Premiere Pro 27.0.0 e no DaVinci Resolve Studio 21.2.1: o mesmo das versões anteriores

- Programa e versão: Adobe Premiere Pro 27.0.0 (2027, versão final) · DaVinci Resolve Studio 21.2.1.7
- Sistema: macOS 27.2.1, Apple M1 Max (arm64), 32 GB · ffmpeg/ffprobe 9.1 (Homebrew) · Python 3.9.6 do sistema
- Confiança: confirmado (1 rodada em cada programa)
- Crédito: Mario Costa
- Como reproduzir: `python3 -m lab.gerar receitas/base/B01.json --verificar`; depois
  - Resolve: pelo MCP do Resolve (`run_script_unsafe`), `lab.bancadas.resolve.preparar(resolve, <caso>, <trabalho>,
    "LAB B01 FORMATOS")`, `stills`, `renderizar`, `esperar_render`;
  - Premiere: `lab.bancadas.premiere` — `instalar()`, `reabrir_premiere("2027")`, `esperar_ponte(vigia=False)`,
    `rodada(<caso>, <trabalho>, "LAB B01 FORMATOS", "2027")`, `remover()` (PlayerDebugMode CSXS 9–14 ligado só durante
    a bancada e devolvido ao estado anterior);
  - nos dois: `python3 -m lab.bancadas.conferir <trabalho> <caso>`.

## O que se viu
As duas versões se comportam como as anteriores registradas no banco (Premiere 25.6.5 / 26.0.2; Resolve 21.1 e o
relato do 21.2.0.6 nesta quarentena). O banco tinha o Premiere **Beta** 27.1.0; esta é a primeira medição do
**27.0.0 final**.

## O que se mediu (o número, o quadro)
**Resolve Studio 21.2.1.7** (`resolve-21.2.1.7-darwin.json`)
- Pool: 6 itens, codecs certos. O OP-Atom entra AGRUPADO (`B01_V01.mxf` com `Audio Ch` 2; o conferidor marca DIFERE).
- 5 timelines, 25 stills: quadro e TC exatos, início 01:00:00:00.
- 5 renders ProRes 422: 250 quadros, códigos e TC certos, claques no segundo (primeira em 0,4–0,9 ms); 777–1349 ms.
- ⛔ Áudio: MP4, MOV e MXF OP1a com L = 300 Hz / R = 400 Hz; XDCAM 8 mono e OP-Atom com L = R = 300 + 400 Hz.

**Premiere Pro 27.0.0** (`premiere-27.0.0-darwin.json`, `premiere-27.0.0-darwin.estrutura.json`)
- A ponte do laboratório subiu (CEP ainda presente no 27.0.0).
- Pool: 8 itens (OP-Atom como V01 + A01 + A02), nenhum recusado; `B01_V01.mxf` com `Audio Ch` 2 (DIFERE, como acima).
- Stills: todos ok, início 01:00:00:00.
- 5 renders (`exportAsMediaDirect`, "Match Source - Apple ProRes 422"): "No Error", 250 quadros, códigos e TC certos.
- ⛔ Áudio: MP4 e MOV com L = 300 / R = 400 Hz; MXF OP1a estéreo, XDCAM 8 mono e OP-Atom com L = R — o mesmo do
  25.6.5 e do 26.0.2.
- Estrutura do .prproj: `Project` versão 46, 58 classes (a impressão digital, para o estudo de downgrade). O .prproj em
  si não vai: ele guarda caminhos da máquina.

## O que não se mediu
- Os consertos do L = R (`SetAudioMapping` no Resolve, "Use File" no Premiere) nestas versões.
- Outras taxas (B02) e os casos B03–B06.
- Windows.
