# Testes do kit: o ffprobe 9.1 resolve a falha do relato do 9.0.2, e o test_multicam FALHA (em vez de pular) sem ffmpeg

- Programa e versão: ffmpeg/ffprobe 9.1 (Homebrew) · pytest 8.4.2 · Python 3.9.6 do sistema
- Sistema: macOS 27.2.1, Apple M1 Max (arm64)
- Confiança: confirmado (nesta máquina); que a mudança é do ffprobe 9.1 e não da build: inferido
- Crédito: Mario Costa
- Como reproduzir: `.venv/bin/python -m pytest laboratorio-de-midia/tests piloto/tests -q -rs`, primeiro numa
  máquina SEM ffmpeg no PATH nem em `~/Library/Application Support/laboratorio-de-midia/ffmpeg`, depois com o 9.1.

## O que se viu
1. **Sem ffmpeg**, a suíte termina com `2 failed, 42 passed, 23 skipped`. As 2 falhas são da classe `Geracao` de
   `laboratorio-de-midia/tests/test_multicam.py` (ex.: `test_m05_slow_quatro_vezes_mais_longo_e_mudo`):
   `FileNotFoundError: ffmpeg não encontrado`, vindo de `lab/multicam.py` → `lab/ffmpeg.py::achar`. Os outros testes
   que precisam do ffmpeg (B01, máscara do Premiere, roto) PULAM com "PULADO — sem ffmpeg"; estes não.
2. **Com o ffprobe 9.1**, `test_prproj_mascara.py::TestMascaraDeObjeto::test_matte_ao_lado_com_a_duracao_da_midia`
   PASSA — o relato `2026-11-25-ffprobe-9-csv-stream-tags` viu esse teste falhar com o 9.0.2 no mesmo macOS 27.2.1
   (linha do stream repetida no CSV com `stream_tags`).

## O que se mediu (o número, o quadro)
- Sem ffmpeg: 42 passaram · 23 pularam · 2 falharam (12 s).
- Com ffmpeg 9.1 (pacote Base gerado): 57 passaram · 10 pularam · 0 falharam (62 s).
- Com ffmpeg 9.1 **e zstd 1.6.0** (Homebrew), mesma máquina, mesmo dia: 61 passaram · 6 pularam · 0 falharam
  (59 s). Os 4 que deixaram de pular precisavam do zstd. Os 6 que restam pulam por falta de dado fora do Git na cópia
  pública (`lab/moldes/sony-s-log3-s-gamut3-cine-rec709-26.0.2-33.cube` em `test_prproj_downgrade.py` ×2;
  `lab/moldes/resolve/mascara_modelo.dvcc` em `test_resolve_mascara.py` ×2) ou por serem só do Windows
  (`piloto/tests/test_maos_por_mensagem.py` ×2).

## O que não se mediu
- O ffprobe 9.1 de outra origem (build oficial, Windows); a saída CSV do 9.1 com o comando do relato anterior não foi
  olhada à mão — só o teste.
- Quais 4 testes exatamente passaram a rodar com o zstd (inferido pela contagem, não listado um a um).
- Sugestão (não aplicada): os testes da classe `Geracao` pularem como os outros quando `ffmpeg.achar` falhar.
