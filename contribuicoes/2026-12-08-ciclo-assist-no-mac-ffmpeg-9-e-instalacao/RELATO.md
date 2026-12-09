# Ciclo Assist 0.1.0 no macOS: o ffmpeg 9 recusa `-vsync` (extração de quadros e identidade visual quebram) e 4 tropeços na instalação

- Programa e versão: Ciclo Assist 0.1.0 (ciclo-assist-kit-nle, cópia pública de 2026-12-08) · ffmpeg 9.1 (Homebrew)
  · Python 3.12.16 (Homebrew) · Rust 1.100.1 (rustup do Homebrew)
- Sistema: macOS 27.2.1, Apple M1 Max (arm64)
- Confiança: confirmado (nesta máquina)
- Crédito: Mario Costa
- Como reproduzir: instalar como o README manda no macOS, com o ffmpeg do Homebrew; `.venv/bin/python -m pytest -q`.

## O que se viu
`12 failed, 2271 passed, 57 skipped`. Lendo as 12 falhas com `--tb=long`:

1. **10 vêm do ffmpeg 9.x, que não aceita mais `-vsync`** (`Unrecognized option 'vsync'. Error splitting the argument
   list`). O app usa `-vsync 0` em `cicloassist/midia/frames.py:105` e `cicloassist/midia/identidade.py:407` (e
   `spikes/o_convertido_casa.py:122`, `modulos/conformar/motor/tools/conferir_conform.py:63`).
   - `test_quadro_certo.py` (3): `ExtracaoFalhou ... Unrecognized option 'vsync'`.
   - `test_identidade.py` (3): `mesma_imagem` devolve -1 → "não consegui comparar o conteúdo".
   - `test_carta.py` (3): o desempate visual dá `visual -1.000`, e os homônimos não se resolvem.
   - `test_premiere.py::test_clipe_ja_convertido_ganha_entrada_PROPRIA_e_copia_o_trabalho`: o convertido não é
     reconhecido (inferido: pelo mesmo caminho da identidade).
   ⚠️ Não é só teste: a extração de quadros e a identidade visual do produto falham com esse ffmpeg.
   ✅ Conserto medido: `-fps_mode passthrough` (existe desde o ffmpeg 5.1, e o próprio app já o usa em
   `cicloassist/midia/cortes.py`) no lugar de `-vsync 0` nos 4 lugares. Com ele: os 10 passam; a suíte fica em
   `2 failed, 2282 passed, 56 skipped` (só os itens 2 e 3 abaixo).
2. `test_painel_do_projeto_windows.py::test_acha_o_projeto_em_ingles_e_em_portugues` roda no Mac e falha
   (`item_do_projeto` devolve None): é um teste do menu nativo do Windows sem `skipif` de plataforma.
3. `test_servico.py::test_o_arrasto_escolhe_um_efeito_compativel`: `NameError: name 'pytest' is not defined` na linha
   510 — o arquivo não importa `pytest`, e o caminho do `pytest.skip` (sem `node` instalado) quebra.

## Tropeços da instalação no macOS (cada um impediu de seguir até ser contornado)
- `app/src-tauri/icons/` só traz `icon.ico`; o `tauri.conf.json` pede `32x32.png`, `256x256.png` e `icon.png`.
  `cargo build` falha: `failed to open icon .../icons/32x32.png`. Contorno: gerar os PNG do `icon.ico`.
- O app acha o próprio código pela pasta `_CICLO ASSIST` (`lib.rs::comando_do_motor`), mas o README manda clonar
  como `ciclo-assist-kit-nle`. Sem isso: "não achei o motor de assistir/preparar/conformar". Contorno: um atalho
  `_CICLO ASSIST -> ciclo-assist-kit-nle` na pasta do kit.
- `ABRIR-APP.command` põe só `~/.cargo/bin` no PATH; com o `rustup` do Homebrew (keg-only) o `cargo` fica em
  `/opt/homebrew/opt/rustup/bin` e o script diz que o Rust não está instalado.
- `tools/gerar_stubs.py`: falta `bancodedadosnles/plugins/avid-panel-sdk/dados/mcapi.proto` na cópia pública do kit.
- Os módulos `sincronizar` e `conformar` precisam de venvs próprias (`modulos/*/.venv`) que o README do macOS não cita.
  Com elas (Python 3.12, `motor/requirements.txt` e `requirements.lock`), os três motores sobem (7817, 7823, 7824).

## O que não se mediu
- O app com o ffmpeg fixado do Sincronizar (`modulos/sincronizar/binarios`), que não vem na cópia pública.
- Windows.
