# Final Cut Pro — como se fala com ele por fora

> 🆕 **Relato de colaborador** (PR #15 do kit, @alfbarros, 2026-12-13; NÃO reproduzido no lab). As confianças abaixo são
> as do colaborador; aqui tudo conta como `inferido` até o laboratório repetir. O `fcp.py` segue na quarentena
> (`contribuicoes/2026-12-13-final-cut-13-fcpxml-por-fora/` no kit) até ser lido e rodado aqui. Primeiro NLE do banco SEM API de edição.

> Medido no **Final Cut Pro 13.0** (`/Applications/Final Cut Pro Creator Studio.app`, bundle
> `com.apple.FinalCutApp`), **macOS 27.2.1**, Apple M4 Pro, 2026-12-13. Outra versão ou outro Mac =
> `hipotese` até remedir. Só macOS (o Final Cut não existe no Windows: na matriz de plataforma o lado
> Windows é `não se aplica`).

O Final Cut **não tem API de edição** (nada como a API de script do Resolve, a gRPC do Media Composer
ou a ponte CEP do Premiere). O que existe, todo por fora:

| via | o que faz | confiança |
|---|---|---|
| **FCPXML** (escrever) | gerar a timeline num arquivo e mandar o Final Cut importar: cortes, clipes, marcadores, títulos, áudio conectado | DTD `confirmado`; importação: ver §3 |
| **FCPXML** (ler) | ler o que o Final Cut exporta (Arquivo › Exportar XML). Na 1.10+ ele pode sair como **pacote** `.fcpxmld` (pasta com `Info.fcpxml`), igual à "pasta FCPXML" do Resolve (`transversal/assinatura-de-origem.md`) | `inferido` |
| **AppleScript** (`ProEditor.sdef`) | ⚠️ **SÓ LEITURA.** Classes `library` › `event` › `project` › `sequence` (nome, id, `start time`, `duration`, `frame duration`, `timecode format`) e o comando `get`. Nenhum verbo de edição. Serve para CONFERIR que uma importação chegou | `confirmado` (lido do `.sdef` do 13.0) |
| **`open -b com.apple.FinalCutApp <arquivo.fcpxml>`** | a porta de entrada da importação | `inferido` |
| **o piloto** | exportar, render, janelas de aviso. Só com "pode pilotar" | — |
| **Workflow Extension** (`.appex`) | painel nativo DENTRO do Final Cut (`com.apple.FinalCut.WorkflowExtension`), ver `plugins/resolve-scripting/workflow-integration.md` §4. Contraria a regra "sempre por fora" e pede app Swift assinado: fica fora do kit por ora | `confirmado` (existe) |

## 1. As DTDs vêm dentro do app

```
<app>/Contents/Frameworks/Interchange.framework/Versions/A/Resources/FCPXMLv1_0.dtd … FCPXMLv1_15.dtd
```

O Final Cut 13.0 traz da **1.0 à 1.15**. Validar contra a DTD do próprio app instalado é o teste
mais barato antes de importar. `confirmado`

⚠️ O `xmllint --dtdvalid` recebe a DTD como **URL** (`Path.as_uri()`): com o caminho cru, o espaço em
"Final Cut Pro Creator Studio.app" dá `xmlSAX2ResolveEntity` / `Could not parse DTD`, e isso
**parece** um FCPXML inválido. `confirmado`

## 2. `fcp.py` — a ferramenta

```
python3 <kit>/contribuicoes/2026-12-13-final-cut-13-fcpxml-por-fora/fcp.py gerar --saida X.fcpxml --biblioteca "~/…/TESTE.fcpbundle" \
        --corte "midia.mov#0#50" --corte "outra.mp4#100#50" --marcador "60:texto"
python3 …/fcp.py validar X.fcpxml      # contra a DTD do Final Cut instalado
python3 …/fcp.py ler X.fcpxml          # resumo: cortes, TC de timeline e de fonte, marcadores
python3 …/fcp.py importar X.fcpxml     # open -b com.apple.FinalCutApp
python3 …/fcp.py listar                # AppleScript: bibliotecas › eventos › projetos abertos
```

- Corte = `arquivo#entrada#duração`, **em quadros** da mídia. O TC de origem vem do `ffprobe`
  (tag `timecode`), e o `start` do clipe é TC de origem + entrada.
- Tempo no FCPXML é racional (`n/ds`): 25 qps → `1/25s`; 29,97 → `1001/30000s`. A ferramenta usa `Fraction`
  e nunca arredonda em ponto flutuante.
- ⛔ **Trava de segurança:** o `gerar` sempre escreve `<library location=…>` apontando para uma biblioteca
  de TESTE e avisa se ela ainda não existe. O `importar` recusa um FCPXML sem biblioteca (a não ser com
  `--sem-biblioteca`).

Testado sem abrir o Final Cut (2026-12-13), com o B01 do laboratório (25 qps, TC 01:00:00:00): 3 cortes, 1
marcador. Válido contra as DTDs 1.11, 1.13, 1.14 e 1.15. Um elemento inventado no `spine` é reprovado. `confirmado`

## 3. Importação no Final Cut — medida em 2026-12-13 (B01, 25 qps)

| pergunta | resultado | confiança |
|---|---|---|
| o FCPXML gerado importa sem aviso? | ⚠️ sem `name` no `<format>`, importa com o aviso "Encountered an unexpected value (format=\"r1\")" (a sequência sai certa mesmo assim). Com `name="FFVideoFormat1080p25"`: **sem aviso** | `confirmado` |
| ⛔ `<library location>` de uma biblioteca que NÃO existe cria a biblioteca? | **NÃO.** O 13.0 abre a janela "Which library do you want to import kit-teste.fcpxml into?" com as bibliotecas RECENTES da pessoa (Locate… / New… / Cancel / Choose). Quem automatiza NUNCA escolhe da lista: pode ser trabalho de verdade. Caminho: criar a biblioteca de teste uma vez (Arquivo › Novo › Biblioteca) | `confirmado` (2026-12-13) |
| com a biblioteca de teste JÁ existente (e até aberta), a importação entra direto nela, sem a janela? | **NÃO**: a janela "Which library…" aparece SEMPRE. A biblioteca do `<library location>` vem na lista; o rodapé mostra o caminho inteiro da linha marcada: confira-o antes de "Choose" | `confirmado` |
| ⛔ biblioteca numa pasta sincronizada pelo iCloud (Documentos/Mesa com "Documentos na nuvem") | o Final Cut RECUSA: "This document cannot be saved to the selected location. Select a local storage device, SAN, or supported SMB location." Use `~/Movies` ou um disco local | `confirmado` |
| ⛔ dá para escolher a pasta no painel "Salvar" (New…) pelo controle de tela do Claude? | **não**: o painel de salvar do macOS é outro processo, e o controle por fundo (`app_*`) não age nele. No controle de tela inteira, Cmd+Shift+G e duplo clique são recusados de propósito. Criar a biblioteca é um gesto da pessoa (ou do piloto do kit, com "pode pilotar") | `confirmado` |
| o TC de fonte e o de timeline chegam como o `ler` diz (quadro queimado na imagem do B01)? | **quadro exato** nos 3 cortes: timeline 01:00:00:00 → MOV quadro 0; 01:00:02:00 → MP4 quadro 100 (TC 01:00:04:00); 01:00:04:00 → MOV quadro 200 (TC 01:00:08:00) | `confirmado` |
| o marcador cai no quadro 60 da timeline? | **sim**: Mark › Next › Marker para em 01:00:02:10, MP4 quadro 110 | `confirmado` |
| o `listar` (AppleScript) enxerga a biblioteca nova? Pede permissão de Automação? | **sim**, enxerga biblioteca › eventos › projetos. Nesta máquina a permissão já valia (nenhum pedido). `get {start time, duration, frame duration, timecode format} of sequence of project …` devolve tempo racional: start 3600/1, duração 6/1, quadro 100/2500, non drop frame | `confirmado` |
| MXF (OP1a, XDCAM, OPAtom) importa direto no 13.0? | — | `pendente` |

## Fontes

- `ProEditor.sdef` e as DTDs do Final Cut 13.0 (lidos nesta máquina, 2026-12-13).
- FCPXML Reference (Apple Developer): https://developer.apple.com/documentation/professional-video-applications/fcpxml-reference
- Primeiro registro de Final Cut no banco: `plugins/resolve-scripting/fontes.md` (Jumper) e
  `transversal/post-producer-arquitetura.md` (FCPXML + AppleScript + GUI num monitor virtual).
- Por que não o CLI-Anything (HKUDS): o método dele parte de um **motor** com API ou linha de comando
  (Blender, GIMP, LibreOffice) e embrulha esse motor. O Final Cut não tem motor exposto, então o
  resultado seria esta mesma camada (gerar FCPXML + `open`) num pacote maior. Avaliado em 2026-12-13.
