# Final Cut Pro 13.0 por fora: gerar FCPXML, importar e conferir quadro a quadro

- Programa e versão: Final Cut Pro 13.0 (bundle `com.apple.FinalCutApp`)            - Sistema: macOS 27.2.1, Apple Silicon (M4 Pro)
- Confiança: confirmado (ida: FCPXML → Final Cut, B01 a 25 qps) · a volta e o MXF não foram medidos
- Crédito: @alfbarros
- Como reproduzir: receita B01 do laboratório (`laboratorio-de-midia`), depois os passos abaixo com o `fcp.py` desta pasta.

O Final Cut é o primeiro NLE do kit sem API de edição. Esta contribuição propõe a pasta
`bancodedadosnles/plugins/final-cut/` com uma ferramenta (`fcp.py`, só a biblioteca padrão do Python + `ffprobe` +
`xmllint`) e o README do que se mediu (`README-proposto-para-plugins-final-cut.md`).

## O que se viu

- **Não há API de edição.** O dicionário AppleScript (`Contents/Resources/ProEditor.sdef`) só LÊ: `library` › `event` ›
  `project` › `sequence` (`start time`, `duration`, `frame duration`, `timecode format`) e o comando `get`. A escrita é
  FCPXML + `open -b com.apple.FinalCutApp <arquivo>`.
- **As DTDs vêm dentro do app**, da 1.0 à 1.15: `Contents/Frameworks/Interchange.framework/Versions/A/Resources/FCPXMLv1_N.dtd`.
  ⚠️ O `xmllint --dtdvalid` precisa da DTD como URL: com o caminho cru, o espaço no nome do app dá
  `Could not parse DTD`, e um FCPXML bom PARECE inválido.
- ⛔ **O `<library location>` não cria biblioteca, e a janela de escolha aparece SEMPRE.** Com a biblioteca inexistente,
  existente ou até já aberta, o 13.0 abre "Which library do you want to import <arquivo> into?" e lista as bibliotecas
  RECENTES da pessoa. Quem automatiza nunca escolhe da lista sem conferir o caminho no rodapé: ali estão os trabalhos
  dela. A biblioteca de teste se cria uma vez à mão (Arquivo › Novo › Biblioteca).
- ⛔ **Biblioteca em pasta sincronizada pelo iCloud é recusada**: "This document cannot be saved to the selected
  location. Select a local storage device, SAN, or supported SMB location." Funcionou em `~/Movies`.
- ⚠️ **Sem `name` no `<format>`**, importa com o aviso "Encountered an unexpected value (format="r1": …/sequence[1]/)".
  A sequência sai certa mesmo assim. Com `name="FFVideoFormat1080p25"`, sai sem aviso.
- O painel Salvar do macOS (o botão "New…" dessa janela) é outro processo, e o controle de tela do Claude não navega
  nele. Criar a biblioteca é gesto da pessoa, ou do piloto com "pode pilotar".

## O que se mediu (o número, o quadro)

B01 (25 qps, TC de origem 01:00:00:00). Três cortes de 50 quadros: MOV 0–50, MP4 100–150, MOV 200–250, e um marcador no
quadro 60 da timeline. Timeline começando em 01:00:00:00.

| timeline | esperado | lido na imagem do Final Cut |
|---|---|---|
| 01:00:00:00 | MOV, TC 01:00:00:00 | quadro 0 ✔ |
| 01:00:02:00 (Mark › Next › Edit) | MP4, TC 01:00:04:00 | quadro 100 ✔ |
| 01:00:02:10 (Mark › Next › Marker) | MP4, TC 01:00:04:10 | quadro 110 ✔ |
| 01:00:04:00 (Mark › Next › Edit) | MOV, TC 01:00:08:00 | quadro 200 ✔ |

AppleScript da sequência importada: `start time` 3600/1, `duration` 6/1, `frame duration` 100/2500, `non drop frame`.
O FCPXML gerado é válido contra as DTDs 1.11, 1.13, 1.14 e 1.15. Um elemento inventado no `spine` é reprovado.

Passos:
```
python3 fcp.py gerar --saida teste.fcpxml --biblioteca "~/Movies/<pasta>/KIT TESTE FCP.fcpbundle" \
   --corte "<B01>/B01_MOV-PRORES.mov#0#50" --corte "<B01>/B01_MP4-H264.mp4#100#50" \
   --corte "<B01>/B01_MOV-PRORES.mov#200#50" --marcador "60:corte no quadro 60"
python3 fcp.py validar teste.fcpxml
python3 fcp.py importar teste.fcpxml        # na janela, escolher KIT TESTE FCP conferindo o caminho
python3 fcp.py listar
```

## O que não se mediu

- A volta: exportar FCPXML do Final Cut e passar no `fcp.py ler` (dá para conferir se ele sai como pacote `.fcpxmld`).
- MXF (OP1a, XDCAM50, OP-Atom), as outras taxas (B02, 29,97 DF) e os layouts de áudio (B03–B06).
- Áudio conectado, títulos, gaps e transições.
- Outras versões do Final Cut e macOS anteriores ao 27.
- Se o pedido de permissão de Automação aparece numa máquina nova: nesta, a permissão já valia.
