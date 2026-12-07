# DaVinci Resolve Studio 21.2.1: o que mudou na API de script, medido com mídia sintética

- Programa e versão: DaVinci Resolve Studio 21.2.1 (build 21.2.1.7), vindo do 21.2.0.5
- Sistema: macOS 27.2.1, Apple Silicon (M2 Ultra); Python 3.9 do sistema, API externa
- Confiança: confirmado — três rodadas no mesmo dia, mesma máquina; Windows não medido
- Como reproduzir: `python3 bateria_api_2121.py <pasta de trabalho vazia>`, com o Resolve Studio aberto. O script gera
  um ProRes 720p25 de 10 s (TC 01:00:00:00) com o ffmpeg, troca para o banco LOCAL, cria projetos
  `LAB_API_2121_*_<data_hora>` lá e volta ao banco que estava aberto. Uma linha JSON por passo.

## O que se viu

O `CHANGELOG.md` da pasta `Developer/Scripting/` ganhou a seção 21.2.1 (datada de 27 nov 2026). Cada item foi medido:

1. **Banco virou "Project Library".** `GetCurrentDatabase`, `GetDatabaseList` e `SetCurrentDatabase` estão como
   obsoletos no `README.md` e **saíram do `DaVinciResolveScript.pyi`**. Os substitutos são
   `GetCurrentProjectLibrary`, `GetProjectLibraryList` e `SetCurrentProjectLibrary`.
   - As chaves mudaram: `ProjectLibraryType` (`'Local'`, `'Network'`, `'Cloud'`), `ProjectLibraryName` e `IpAddress`.
     Antes eram `DbType` (`'Disk'`, `'PostgreSQL'`), `DbName` e `IpAddress`.
   - No 21.2.1 **os dois conjuntos respondem**. Código que testa `DbType == "Disk"` continua funcionando, por ora.
2. **`MediaPool.ImportTimelineFromFile` ganhou `setProjectSettings`, ligado por padrão.**
   - Com o padrão ou `True`, importar um DRT muda **o projeto** para a taxa e o tamanho do DRT.
   - Com `False`, o projeto fica como estava e só a timeline importada leva as configurações do DRT.
   - ⚠️ Isto importa para quem importa um molde ou uma timeline auxiliar dentro do projeto da pessoa.
3. **`Get/SetLeftOffset` e `Get/SetRightOffset` falham em itens sem mídia**, como um gerador: o `Get` devolve `None`
   e o `Set` devolve `False`. Os novos `TimelineItem.SetStart` e `SetEnd` funcionam no gerador e no clipe. No clipe,
   o áudio ligado acompanha (`updateLinkedItems` vem ligado por padrão).
4. **`RenderAtSourceResolution` só é aceita no modo "Individual clips".** No modo "Single clip",
   `SetRenderSettings({"RenderAtSourceResolution": True})` devolve `False`. O changelog não diz isso.
   - Se essa chave vier no mesmo dicionário que outras, a chamada inteira devolve `False`, mas **as outras chaves são
     aplicadas**.
   - `DisableSizingAndBlankingOutput` e `FlatPass` são aceitas nos dois modos e aparecem no `GetRenderJobList`.
   - As constantes `resolve.FLAT_PASS_*` são float (0.0, 1.0, 2.0); int também é aceito.
5. **Timeline com nome repetido:** `CreateEmptyTimeline` devolve `None` na hora e **sem diálogo modal** (conferido
   na tela). Antes, o diálogo travava a automação.
6. **Outros, conforme o changelog:**
   - `TimelineItem.DecomposeInPlace` devolve o clipe ao mesmo lugar.
   - `Folder.SetName` funciona.
   - `GetClipProperty(None, {"skipEmpty": True})` omite as propriedades vazias.
   - `GetRemoteRenderingWorkstations` devolve `[]` sem rede de render, e o job traz `RemoteWorkstation: ""`.

## O que se mediu (o número, o quadro)

| passo | resultado |
|---|---|
| `GetCurrentProjectLibrary` (banco de rede aberto) | `{'ProjectLibraryType': 'Network', 'ProjectLibraryName': '<nome>', 'IpAddress': '127.0.0.1'}` |
| `GetProjectLibraryList` | o banco local vem como `{'ProjectLibraryType': 'Local', 'ProjectLibraryName': 'Local Database'}` |
| `SetCurrentProjectLibrary` (ida para o local e volta) | `True` / `True` |
| DRT 720p25 → projeto novo 1080p24, padrão ou `True` | projeto vira 25 / 1280×720 |
| idem com `setProjectSettings: False` | projeto fica 24 / 1920×1080; timeline 25 / 1280×720 |
| clipe de 250 quadros em 90000: `SetStart(+25)`, `SetEnd(−25)` | 90025–90225, left/right offset 25/25, áudio 90025–90225 |
| gerador "10 Step": `GetLeftOffset` / `SetLeftOffset(10)` / `SetRightOffset(10)` | `None` / `False` / `False` |
| gerador 90300–90425: `SetEnd(+50)`, `SetStart(+10)` | 90310–90475 |
| `RenderAtSourceResolution` em Single clip / em Individual clips | `False` / `True` (e o job mostra `True`) |
| `GetClipProperty` sem / com `skipEmpty` | 263 / 44 chaves |
| `CreateEmptyTimeline` com nome repetido | `None`, sem diálogo |

## O que não se mediu

- Windows, e o Resolve gratuito (que não tem API externa).
- Se `setProjectSettings` também vale para AAF, XML e EDL (só o DRT foi medido).
- Se o 21.2.0.5 já mudava o projeto ao importar DRT. Ou seja: se a mudança está só na opção nova ou também no padrão.
- Se `SetFades` passou a ser salvo, se `GetSelectedClips` devolve transições e o adiamento das chamadas de Fusion
  durante o salvamento: itens do changelog que não entraram na bateria.
- Render remoto com uma estação de verdade.
- Quando as funções antigas de banco vão parar de responder.

## O ajuste proposto ao laboratório (`laboratorio-21.2.1.patch`)

Esta pasta não pode mexer em `laboratorio-de-midia/`; o patch mostra a mudança para o mantenedor aplicar se quiser:

- `lab/prmf_para_resolve.py`: um `banco_local(pm)` que usa `GetCurrentProjectLibrary` e cai para `GetCurrentDatabase`
  nas versões anteriores ao 21.2.1. Conferido contra o 21.2.1 (banco de rede → `False`) e com um objeto que só tem a
  função antiga (`DbType 'Disk'` → `True`).
- `setProjectSettings: False` nas três importações do laboratório (o molde do nó em `prmf_para_resolve.py`,
  `bancadas/avid_resolve.py`, `bancadas/resolve_mascara_dlpc.py`), para que um import não mude o projeto.
  - ⚠️ Não medido em versões anteriores ao 21.2.1; a suposição é que elas ignoram a chave.
  - Os testes `tests/test_resolve_mascara.py` passam (6, 2 pulados por falta de mídia real).
