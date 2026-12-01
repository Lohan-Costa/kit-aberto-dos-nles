# Resolve 21.1.2: relink Windows → Mac pelo Change Source Folder, AAF do Avid pela API religando à mídia do projeto, e a entrega de um episódio ao colorista (Windows)

- Programa e versão: DaVinci Resolve Studio 21.1.2.10 (API Python externa) · Avid Media Composer como origem do AAF
- Sistema: macOS 26 (Intel), monitor 2560×1440; banco de projetos PostgreSQL compartilhado com um colorista no Windows;
  mídia em dois volumes SMB (no Windows, as letras `X:` e `U:`; no Mac, `/Volumes/<servidor A>` e `/Volumes/<servidor B>`)
- Confiança: **confirmado** nesta máquina, num projeto real (~7.900 clipes; timeline de ~1.100 planos), cada passo
  conferido pela API (`GetClipProperty("File Path")` + `os.path.exists`, contagem de `GetMediaPoolItem()` por item).
  Não foi reproduzido com mídia sintética do laboratório (ver "O que não se mediu").
- Como reproduzir: os passos de cada seção abaixo.

## O que se viu

### 1. Change Source Folder (interface; a API não tem)
- ⛔ **O campo "To" perde a barra FINAL.** From `X:/` + To `/Volumes/<servidor A>/` gravou
  `/Volumes/<servidor A>PASTA/…` (o `/` sumiu). Conserto: um Change Source Folder por pasta de 1º nível
  (From `/Volumes/<servidor A>PASTA` → To `/Volumes/<servidor A>/PASTA`), sem barra no fim de nenhum campo.
- ✅ **O "Change From" abre PREENCHIDO** com a pasta comum dos clipes selecionados. **Se abrir vazio, a seleção está
  errada** (no caso, misturava clipes de duas letras de drive). Corrija a seleção em vez de digitar o From.
- ✅ No sentido contrário (devolver ao Windows): From `/Volumes/<servidor A>` (preenchido) → To `X:` (sem barra) dá
  `X:/PASTA/…`, o formato que o projeto do colorista já usava.
- Juntar clipes de muitas bins numa seleção só: **Smart Bin** com *MediaPool Properties ▸ File Path ▸ contains* (`:/` pega
  todo caminho do Windows; depois o nome de cada pasta), Cmd+A, Change Source Folder. A Smart Bin esvazia sozinha quando
  o caminho deixa de casar, o que serve de prova visual.
- ⚠️ O "To" tem **autocompletar** com o histórico (o trecho realçado depois do texto digitado): apague a seleção antes do Change.

### 2. AAF do Avid pela API, religando à mídia que JÁ está no projeto
- ⭐ `MediaPool.ImportTimelineFromFile(aaf, {"importSourceClips": False, "sourceClipsFolders": [todas as pastas do pool]})`
  faz o mesmo que o import pela tela com "Automatically set project settings" e "Automatically import source clips into
  media pool" **desmarcados**: 2,1 s, 1.093/1.093 planos online, nenhum clipe duplicado no pool. A lista de pastas é
  montada à mão (recursiva por `GetSubFolderList`). A timeline cai na pasta de `SetCurrentFolder`.
- ⛔ `importSourceClips: False` **sem** `sourceClipsFolders`: a timeline nasce com os itens todos SEM clipe (offline).
- ⛔⛔ `importSourceClips: True` num projeto de ~7.900 clipes: ficou 5 min parado depois de avisos
  `Effect type 'Stabilize_2' is not supported`, a chamada devolveu falso e o Resolve caiu (log: SIGTERM, depois
  `Incorrect mutex locking order`, abort).
- Um clipe de taxa diferente (ponta 23,976 numa timeline 29,97, com o nome no AAF SEM extensão) não casou: foi religado à mão.

### 3. Outras chamadas medidas
- `MediaPool.AppendToTimeline([{…"startFrame", "endFrame"…}])`: o **`endFrame` é exclusivo**. Para o clipe inteiro de N
  quadros, use `endFrame: N` (com N−1 o item sai um quadro curto).
- ⭐ `MediaPool.RelinkClips([itens], pasta)` **funciona**: 3 clipes de outro volume, copiados para uma pasta plana, mudaram
  de caminho e mantiveram nome, TC, IDT e o item na timeline. (`MediaPoolItem.ReplaceClip`, ao contrário, renomeia o item e
  volta o Input Color Space para "Project".)
- **Duplicar projeto** (não existe na API): `ProjectManager.ExportProject(nome, drp, True)` + `ImportProject(drp, novo)`,
  1,5 s + 5,6 s, com as mesmas pastas, os settings (ACEScct) e o conteúdo.
- **Levar uma timeline a outro projeto só com as mídias dela**: `Timeline.Export(drt, resolve.EXPORT_DRT)` →
  `ImportTimelineFromFile(drt, {})` no outro projeto. Vieram só os clipes usados, mais a timeline, tudo online, na pasta
  corrente; o IDT de cada clipe viaja no DRT.
- Timeline "sem o ícone de AAF": `CreateEmptyTimeline` + `SetStartTimecode` + `AddTrack` e, pela tela, Cmd+A/Cmd+C na
  timeline de origem, `SetCurrentTimeline` na nova, Home, Cmd+V. Comparada item a item (nome, posição, trecho da fonte,
  arquivo): 0 diferenças. Os markers de timeline não vêm na cópia.

### 4. Para quem pilota a interface (piloto do kit)
- ⚠️ Os campos de texto desses diálogos **redesenham atrasado**: a foto tirada logo depois de digitar mostrou o valor antigo,
  e o texto acabou digitado duas vezes. Espere ~3 s e fotografe de novo antes de confirmar.
- ⚠️ O submenu **Clip Operations muda de tamanho**: com certos clipes ganha "Create Bin with Selected Clips" no topo (e,
  com um clipe só, "Replace Selected Clip…"), e os itens descem uma linha. Um clique pela posição antiga abriu "Relink
  Selected Clips…" (seletor de pastas do macOS; cancelado). Fotografe com o cursor SOBRE o item antes de clicar.

## O que se mediu (o número, o quadro)

| caso | resultado |
|---|---|
| Change Source Folder com To terminado em `/` | `/Volumes/<servidor A>PASTA/…` (7.699 clipes com o caminho quebrado; consertado por pasta) |
| To sem barra, pasta por pasta | 7.703 + 102 clipes online, 0 arquivos faltando |
| AAF, `False` + `sourceClipsFolders` | 1.093/1.093 planos online; pool +1 item (a timeline) |
| AAF, `False` sem `sourceClipsFolders` | 0/1.097 com clipe |
| AAF, `True` | 304 s e queda do Resolve |
| `AppendToTimeline`, REF de 87.941 q, `endFrame` 87.940 / 87.941 | termina 1 q antes / exato |
| `RelinkClips` (3 clipes) | caminho novo; nome, TC, IDT e o item na timeline iguais |
| DRT entre projetos | 382 clipes (só os usados) + a timeline, 0 offline |
| Change Source Folder `/Volumes/<servidor A>` → `X:` | 382/382 em `X:/…` |

## O que não se mediu

- Nada disso foi reproduzido com mídia sintética do laboratório. A receita seria: projeto com clipes em dois volumes,
  Change Source Folder com e sem barra final; e um AAF de sequência curta importado das três formas acima.
- Resolve no Windows (se o "To" perde a barra lá também): `pendente`.
- `importSourceClips: True` num projeto pequeno: não se sabe se a queda depende do tamanho do pool ou do efeito
  `Stabilize_2` no AAF.
- `RelinkClips` com subpastas, ou com nomes repetidos em pastas diferentes: não medido (só uma pasta plana).
