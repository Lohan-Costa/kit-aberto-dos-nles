# O ARO no Windows — dirigir o Media Composer 2021 por dentro, sem gRPC, sem painel e sem administrador

> **Versão medida:** Avid Media Composer **2021.12.10.56256** (Windows 11), trial, build release
> (`getInfo` = `rel.MC2021.12_R56256`, `codeModDate` 20211118). **Impressão digital:** o `MC_AROstart` em `exe+0x9be8b4`
> com o prólogo `48 89 5c 24 08 57 48 83 ec 20`. Fora desta build, os endereços voltam a `hipotese`; o CONTRATO (slots e
> nomes) deve valer, como valeu do Mac 25.12 para cá. Medido em 2026-11-30 (Ciclo Assist, sessão noturna autônoma).
> Código: `_CICLO ASSIST/modulos/conformar/tools/aro/windows/` (`ciclo_aro.c`, `aro_win.py`, `mapa_menus.py`).
> O lado Mac (25.12) e a tese: [arrastar.md](arrastar.md) §"O ARO como CANAL DE CONTROLE para o MC ANTIGO".

## Por que importa

O MC 2021.12 **não tem gRPC 9100 nem Panel SDK** ([ativar-no-2021-ftf.md](ativar-no-2021-ftf.md), medido 17/10). A tese de
25/10 era que o ARO — a automação de testes interna da Avid ("AvidSatin"), velha e estável — servisse de canal para o MC
antigo. ✅ **`confirmado`: serve.** Com uma DLL nossa no lugar da `AvidRemoteObjects364.dll` que a Avid não distribui, o
MC 2021 registra nela **655 funções** (70 tabelas) e nós as chamamos por um socket local — inclusive **executar qualquer
item de menu** (o "DoCommand" do 2021), criar e abrir bins, ler projeto/versão/janelas.

## Como o MC 2021 carrega o ARO — `confirmado` (estático + execução)

| ponto | o que o exe faz |
|---|---|
| ligar | ⚠️ **diferente do Mac 25.12:** NÃO liga sozinho na abertura. `exe+0x9be60c` só chama o `MC_AROstart` se houver porta (`-arotcpport`, ou `C:\AvidSatin\params\AROStartupOptions.txt`). Também há o **comando de console `AROstart <porta>`** ("starts the Avid Remote Objects server") |
| carregar | `SHGetFolderPathW(CSIDL_PROGRAM_FILES_COMMON=0x2b)` + `L"\Avid\ARO\AvidRemoteObjects364.dll"` → **`C:\Program Files\Common Files\Avid\ARO\AvidRemoteObjects364.dll`** → `LoadLibraryW` (pela IAT do exe) → `ARO_VersionNumber()` **≥ 2014 (0x7de)** → `ARO_Init(&servidor)` == 0 e servidor ≠ NULL → `ARO_Release` guardado. Falha: "LoadLibrary failed: Check your Program Files\Common Files\Avid\ARO directory…" (só log) |
| subir | `servidor->vtable[1](porta, 0)` == 0 (porta 0 → **12345**) → `RegisterClasses` (`exe+0x9c03b0`) → um `QTimer` de 10 ms |
| a pasta | ⛔ `Common Files\Avid` é só de **Administradores** (Users = RX). `C:\` deixa o usuário criar pasta (`C:\AvidSatin` não exige admin) |

## ⭐⭐ Sem administrador: a DLL INJETADA desvia o carregador para si mesma — `confirmado`

O app injeta a DLL no MC aberto (mesmo usuário, integridade média: `OpenProcess` + `VirtualAllocEx` +
`CreateRemoteThread(LoadLibraryW)` — sem UAC). Dentro do MC, a DLL:
1. confere a build pelo `VERSIONINFO` do exe (21.12.10.56256) e o prólogo do `MC_AROstart`;
2. troca a entrada `LoadLibraryW` da **IAT do exe** por uma função nossa que, quando o nome termina em
   `AvidRemoteObjects364.dll`, devolve **o próprio módulo**;
3. subclassifica a janela principal (`GWLP_WNDPROC`) — a mensagem registrada roda código **na thread principal**
   (o equivalente do `dispatch_async` à main do Mac);
4. pela mensagem, chama o `MC_AROstart(12345)` do próprio MC → o carregador "acha" a DLL → `ARO_Init` aceita → o MC
   registra tudo nela; a IAT é devolvida em seguida.

Medido: injetada às 22:46:40.956, **3 ms depois** o MC já tinha chamado `ARO_VersionNumber`/`ARO_Init`/`Start(12345)` e
registrado as classes; o MC seguiu estável (tela de projetos → projeto novo → comandos), por horas.
O `getMCinfo` do MC passa a dizer `aroDLLpath` = o caminho da nossa DLL. ⭐ Nenhum arquivo da Avid é tocado; nada de
licença/ativação é contornado (o trial seguiu pedindo o Continue) — é integração, como o gRPC do 2023+.

⚠️ Instalada no caminho fixo (com administrador, uma vez), a mesma DLL serve sem injeção — mas o 2021 ainda precisa
do gatilho (`AROStartupOptions.txt` com `-arotcpport` ou o `AROstart` do console). `pendente` medir esse caminho.

## O contrato no Windows — `confirmado` (= o do Mac com o índice −1: o MSVC tem um destrutor só)

Função ARO: `f(AROincoming *in, AROserver *srv, AROoutgoing *out)`, na thread principal.

| interface | slots (índice da vtable) |
|---|---|
| `in` | `[1]` quantos argumentos · `[18]("nome")` argumento inteiro · `[30]("nome")` argumento texto (`const char*`) · `[34]` id do objeto-alvo · `[37]` fim da leitura |
| `srv` | `[1]` Start(porta, flag) · `[3]` o log do MC (a cada ~16 ms) · `[6](classe, mãe, tabela)` · `[7](classe, tabela)` · `[9](classe, nome, função)` método avulso · `[11](nome, função)` global avulsa · `[12](tabela)` **funções GLOBAIS** (sem classe) · `[13]` RegisterObject(classe, obj, &id) · `[14]` LookupObject(id, &obj) · `[31]` o pulso |
| `out` | `[1]` AddBool(v, nome) · `[2]` AddInt · `[10]` AddString(`const char*`, nome) · `[12]` AddObjectID(id, nome) · `[16]` Finish · `[19]` AddError |

Tabela = pares `{const char* nome, função}` terminados em `{0,0}` (as mesmas do Mac). Os NOMES DOS ARGUMENTOS aparecem
no eco das chamadas `in[18]/in[30]` — chame sem argumento e a própria função diz o que pede.

## O que já foi feito por ele no MC 2021 — `confirmado`

| pedido (classe.método, args) | resultado |
|---|---|
| `MediaComposerApp.GetVersionInfo` | major 21, minor 12, `rel.MC2021.12_R56256` |
| `global.GetMCinfo` | modelo, versão, `activeWindowTitle`, `aroDLLpath`… |
| `global.GetApplication` / `GetBartender` | os objetos aplicação e barra de menus |
| ⭐⭐ `ABartender.SelectMenuItem(menuName, itemName)` | **executa o item de menu** — `Tools › List Tool` abriu; `File › Save All Bins` tirou o `*` da bin. Com o MC **atrás do terminal**, sem mouse e sem foco |
| `ABartender.GetMenuName/GetMenuItemCount/GetMenuItemName/GetMenuItemState` | o mapa inteiro: 12 menus e o **`nicknum` de cada item** |
| `ProjectWindow.OpenOrCreateBinUsingName(name)` | criou a bin `ARO PROVA.avb` no disco e devolveu a janela |
| `AProject.GetProjectName` / `GetPathName` | `ARO 2021 LAB` / o `.avp` |
| `global.ExecuteConsoleCommand(command)` | executa (a saída vai à janela Console; capturar: `pendente`) |

### ✅✅✅ A DIÁRIA INTEIRA NO MC 2021: Resolve → OP-Atom → MC → câmera → som → sincronizar → subclipes (2026-12-01)

A receita "Preparar a diária no Media Composer" do Ciclo Assist rodou **8 de 8** no 21.12.10, do zero (projeto novo
criado pelo app), pelo mesmo desenho do relink: o `MediaComposer()` do Assist e o do motor do Sincronizar entregam um
adaptador do 2021 quando o EXECUTÁVEL do MC aberto é < 23. Câmera 8,8 s, som 9,8 s, sync + subclipes 19,6 s; a
timeline M06 com o som direto online (forma de onda) e 4 subclipes — conferido na foto.
- ⭐ **Taxa do projeto sem a API: o `.avp`.** O pyavb lê o `.avp` com o tipo trocado (`jpTA` → `boTA` numa cópia) e a
  raiz `Iprj` ignorada: o `ATTR` traz `PRJ_PROJ_TYPE` (16 num projeto 1080p/25), que é a MESMA tabela do
  `SEQUERNCE_FORMAT_TYPE` (`transversal/operacoes.md`); `PRJ_HDRASTER_WIDTH` dá a largura. Os enums do ARO
  (`AProject.GetVideoFormat` = 5) não servem: a tabela deles só nomeia NONE/NTSC/PAL.
  ⛔ **O `ATTR` do projeto não fica sempre no começo** (2026-12-01): no PRODUCAO-A (criado no 24.6, aberto no 2021; `.avp`
  de 33 KB, 183 objetos) ele é o objeto 105, e um leitor que olhava os 63 primeiros devolvia vazio → "formato não
  medido" (tipo 9 = 23,976, largura 1920). Varrer todos e parar no `PRJ_PROJ_TYPE` (0,29 s).
- ⭐ **Leitura das bins pelo DISCO** (o motor do Sincronizar): salvar pelo núcleo e ler a `.avb` dá as colunas que o
  Órbita usa — `Tracks` ("V1 A1-2", das trilhas do master), `Frame Count Duration` (o comprimento), `Drive`
  ("RÓTULO (D:)", o volume com `Avid MediaFiles`); a mídia gerenciada segue pelo plano B do UMID.
- ⛔⛔ **Bin escrita POR FORA abre "limpa" no 2021:** nem o "Save All Bins" nem o "Close" a gravam (a `M06.avb` do
  sync ficou com 7 KB, sem os masters; o Subclipar recusa "ainda não foi salva"). `BinWindow.ChangeMobName(mob,
  newName)` num item e de volta deixa a bin com `*` e o Save All grava (→ 158 KB). (`aro.gravar_bin`)
- ⛔ **A DLL injetada durante a ABERTURA do MC se prende à tela de abertura** (o título também é "Avid Media
  Composer"); morta ela, todo pedido dá "a thread principal nao respondeu". Só a janela COM PROJETO (" - " no
  título) — na DLL e no `garantir`; e a DLL re-acha a janela se a guardada morrer.
- O "Save All Bins" CINZA (`SelectMenuItem` → `enabled = 0`) = nada modificado: não é falha.
- O `ImportFile` do 2021 (o "Import Media…" pelo ARO) numa bin aberta pelo NOME: ela vira contêiner flutuante
  ("Bins.N"); focar o contêiner nativo em que ela é a janela ativa do Qt dá o foco certo (a receita do `fechar_bin`).
- O seletor de PASTA do Windows (`IFileOpenDialog` + `FOS_PICKFOLDERS`) dirigido por mensagem: o caminho no campo + OK
  ENTRA na pasta; com o caminho ainda no campo cada OK entra de novo (laço). Campo VAZIO + OK = "usar esta pasta".

### ✅✅✅ O RELINK DO CONFORMAR NO MC 2021, DE PONTA A PONTA (2026-12-01, 21.12.10 Windows)

O `relink_avb.aplicar` (a rota da bin, ADR 0013) roda SEM MUDAR UMA LINHA: o Conformar troca o `MediaComposer` por um
`MediaComposer2021` com a mesma cara (`modulos/conformar/.../avid/mc2021.py`) que manda cada operação ao núcleo do Assist
(`POST /nucleo/avid/aro/fazer`, lista FECHADA em `cicloassist/avid/aro.py::_OPERACOES`): `CreateBin` → bin vazia do
pyavb + `OpenBinUsingName`; `LinkFile` → o Source Browser (a receita abaixo); `OpenBin`/`CloseBin`; `DoCommand(1004)` →
"Save All Bins"; `LoadMobsIntoViewer(Record)` → `MonPane.SetComposition`; `GetBinFromMob` → as `.avb` do disco.
Medido no lab BL01 (dailies → `ORIGINAIS_2398`): preparar 2,2 s; aplicar 18,6 s; **4 de 4 masters online** (1 link pelo
Source Browser como molde, 2 clonados pelo `injetar_irmaos`, 1 reaproveitado); a `_SEQ` aberta e a timeline no Record
com o quadro do ORIGINAL (3840×2160) — conferido na foto.
- ⛔ **O item novo do link aparece na bin ANTES de ganhar o nome** (`GetName` = "" no 1º link numa bin nova): julgar
  na hora contou um link CERTO como falha e a timeline ficou no master velho (o novo, órfão na `_MIDIAS`). Esperar o
  nome (até 8 s) antes de julgar.
- ⚠️ O título de bin com alteração não salva vem com "* " na frente ("* ARO VAZIA") — comparar sem a marca.
- ~~Acabamento pendente: o Source Browser fica aberto depois do relink.~~ Fecha no fim (`fechar_source_browser`).

#### ✅✅ PELO PAINEL, pilotado (2026-12-02, 21.12.10, projeto PRODUCAO-A 23,98) — `confirmado`
A aba Conformar inteira, clicada como o editor: **Carregar a sequência aberta** (BL01 importada pelo `aro.importar`
numa bin visível) → a pasta `ORIGINAIS_2398` pelo seletor nativo → **Ler sequência** ("4 de 4 encontradas") →
**Relinkar sequência** ("Trazendo o vídeo…", ~25 s) → PRONTO: "4 de 4 mídias online · 18 clipes · a timeline está no
Record", pasta `PRODUCAO-A 1` (`_SEQ` + `_MIDIAS`), o Source Browser fechado sozinho. Log: `LinkFile 4/4 em 13,0 s
(mediana 3,18 s)`, 2 linkados pelo MC + 2 injetados do molde, 18 referências trocadas.
- ⭐ **O Record lido por dentro: `ComposerWindow.GetRecMon` → `MonPane.GetMob`** (1 ms) dá o objeto; `MOBID <obj>` a
  identidade e `AComponent.GetName` o nome. É o `GetViewerMobs` que o 2021 não tem — o botão "Carregar a sequência
  aberta" dava "GetViewerMobs não existe no Media Composer 2021" (`aro.sequencia_no_record`). E o nome tem de vir do
  OBJETO: a sequência recém-importada ainda não está em bin salva, e o nome pelas `.avb` do disco devolvia nada ("o
  Media Composer não conhece esse mob").
- ⛔⛔ **`std::exception` no monitor = ESTADO DA SESSÃO do MC, não a mídia** (medido): depois de ~7 h de sessão (centenas
  de chamadas do ARO, links, importações), todo `.mov` ProRes linkado — inclusive um link PURO do Source Browser, sem
  nada nosso depois, e um original de 1080 — mostrava `std::exception` no Source e no Record; o master gerenciado
  (MXF) mostrava imagem. O EVENTLOG não registrou nada. Fechar (`abrir.fechar()`, 16 s) e reabrir o MC: os 4 masters
  do relink (os 2 do link e os 2 CLONADOS) com o quadro certo — câmera, take, TC de início e raster de cada arquivo.
  ⇒ Ver `std::exception` depois de um relink: reabrir o MC ANTES de suspeitar do relink.
  ⛔ **Mas nem todo `std::exception` é sessão** (2026-12-15, MC 21.12.10 trial, projeto 1080i/59.94): clipes linkados
  de `.mov` **ProRes 4444 com alpha** (`yuva444p12le`, 29,97p, embrulhados em Matte Key no Source Browser) seguiram em
  `std::exception` com o MC RECÉM-ABERTO (27 s depois do Open, ARO injetado só para carregar), na sequência e sozinhos
  no Source, e também dando play pela bin (autor).
  ⭐⭐ **O que destravou: só ABRIR a janela Source Settings do clipe linkado** (autor, mesmo dia, sem querer). Depois
  disso, a sequência inteira (v13, 5 artes linkadas) tocou com imagem e alpha certos. A janela **não gravou nada**:
  o `salvar()` pelo ARO logo depois não regravou nenhuma bin (nenhuma estava suja) ⇒ o que mudou foi o estado do
  leitor AMA na MEMÓRIA, não o dado do clipe. Hipótese: o leitor do QuickTime/ProRes 4444 nasce quebrado no 1º uso
  e a Source Settings o reabre. Não medido: se vale para um clipe ou para todos os do mesmo arquivo/plugin, e se
  volta na próxima abertura do MC. ⇒ antes de concluir "o link não serve", abrir a Source Settings de um clipe
  linkado e olhar de novo.
  Comparada a bin `ARTES LINK 2997` no Attic (.1 antes, .2 depois da Source Settings de UMA mídia, .3 depois de uma
  mudança qualquer do autor): o MC gravou `_IMAGE_BOUNDS_OVERRIDE` (`<Framing>-800/1 -450/1 1600/1 900/1</Framing>`)
  no mob FÍSICO (CDCI) de **2** das 5 artes (`rdp HJ`, `rdp AM` — as tocadas, não só a aberta) e
  `_IGNORE_TRACKING = 0` no efeito dos clipes tocados; nada no descritor. As outras 3 tocam SEM o bounds ⇒ o dado
  gravado não é a cura; a cura é o estado em memória. Ainda não medido: se volta na próxima abertura do MC. ⚠️ A foto de 01/12 09:45
  mostrava só o 1º plano (o master reaproveitado); a prova dos clonados é esta.
- ✅✅ **E o SOM DIRETO** (2026-12-02, projeto `TESTE AUTOMACAO MC 0112C`, 25 qps): a timeline M06 da diária (V1 OP-Atom
  gerenciado, A1–A2 WAV autorado pelo Sincronizar, A3–A4 som da câmera) relinkada pelo painel para o laboratório
  `multicam/M06_4TOMADAS` (os mesmos arquivos noutro caminho): 8 de 8 online, **4 WAV autorados pelo pyavb** (nenhuma
  chamada ao MC para o áudio — o 2021 não precisa de nada a mais), 1 vídeo linkado + 3 clonados, 20 referências. No MC:
  a forma de onda nos mesmos lugares, o quadro certo, e a cadeia autorada no formato do Avid (o mob físico com TC 0 e o
  do arquivo entrando nele em 900075 = 10:00:03:00, o mesmo início de antes). Dos WAVs repetidos em `SOM DIRETO` e
  `_para_consolidar`, o casamento pegou os de `SOM DIRETO`.
- ⛔ **A abertura de um projeto com bins SOLTAS chamava o agente do piloto** (MC 21.12, PRODUCAO-A, medido por sonda):
  o MC reabre ~22 janelas "Bins.N" pequenas e habilitadas enquanto a principal está DESABILITADA (carregando); o
  `socorro._modal` tomou a "Bins.21" por modal inesperado (aos 42 s) → o abrir desistia → agente (US$ 0,011–0,016, ~15 s).
  Painel solto (`janela.e_painel`: Bins, Timeline, Composer… + ".N") não é modal nem aviso: 48,0 s, US$ 0. E a barra
  de carregar com TEXTO ("Reading 'Ciclo Media Settings'", 402×125, o título do aviso de teclado) era guardada como
  "aviso DESCONHECIDO": a forma (≥ 3:1) a separa.
- ⛔ **`OpenOrCreateBinUsingName` de uma bin NOVA a cria numa aba ESCONDIDA** (`IsVisible` 1, `IsActiveWindow` 0
  depois do `SelectAndShow`, nenhuma janela "Bins.N" nova): o `aro.importar` recusa, certo ("não deixou a bin ativa").
  Importar numa bin que já é aba à vista funciona (5,1 s, 1 sequência + 4 masters).

### ⭐⭐⭐ O LINK SEM COORDENADA DE FOTO (2026-12-01, MC 21.12.10) — a receita que o relink usa

Tudo pelo próprio MC, com o Source Browser à frente (`janela.focar` no hwnd "Source Browser"; `GetActiveWindowTitle` confere):
1. Destino: `SetQtComboBox(widgetHierarchy="BinPopupBox_m_targetBin", selection=<nome da bin ABERTA>)`; `GetQtWidgetText(
   widgetName="BinPopupBox_m_targetBin")` confere. (Sem isso o destino é a última bin aberta.)
2. `SetSourceWindowPath(..., path=<PASTA>)`. ⛔⛔ Com caminho de ARQUIVO abre o modal "Please check the path. The current
   entry is invalid" e o canal fica mudo ("a thread principal não respondeu") até o OK (WM_CLOSE no diálogo resolve).
3. Existe? `GetSourceBrowserWindowColumnText(viewId="TextView_m_textView", clipName=<nome COM extensão>, column="Name")`
   → `columnText`, ou "Could not find item" (o nome sem extensão também dá "not found").
4. ⭐ `QtSetText(widgetName="FindLineEdit_m_findEdit", text=<nome com extensão>)`: a busca NÃO filtra — ela LEVA O ACHADO
   PARA A 1ª LINHA. ⛔ A busca por digitação na lista (`QtKeyType` com o foco na `TextView`) funcionou 2 vezes e falhou
   1 (linkou a 1ª linha, B02_24, no lugar do B02_30) — não usar.
5. `GetQtWidgetRect(widget=...)` dá coordenadas de TELA (o "Y que não batia" de 30/11 era outra referência): 1ª linha =
   `TextViewHeader_m_header.bottom + 11` (linhas de 22 px); `ClickAtCoordinates` nela;
   `GetSelectedQTreeViewItemCoords(viewId="TextView_m_textView")` → o y da seleção confere que é a 1ª.
6. Link: `ClickAtCoordinates` no centro do `GetQtWidgetRect("QPushButton_m_addToBinBtn")`. 0,5 s por arquivo (MOV ProRes
   e MXF OP1a); o item novo aparece no `GetDisplayedMobs` da bin; conferir NOME = nome do arquivo sem extensão;
   `MOBID <objeto>` dá o MobID.
- As outras peças do relink, medidas no mesmo dia: bin VAZIA gravada pelo pyavb (`avb.open()`, uid novo) numa SUBPASTA do
  projeto → `ProjectWindow.OpenBinUsingName(name=<nome>)` a acha e abre (o `OpenBinUsingPath` deu "Could not open bin."
  com caminho absoluto, relativo e pasta+nome). Aberta assim, vira um contêiner flutuante "Bins.N". FECHAR: focar o
  hwnd nativo do contêiner (o título do Qt passa a ser a bin) + `AApplication.BroadcastNickNum(1003)` ("Close"). ⛔ O
  objeto da BinWindow fechada fica INVÁLIDO (ACCESS_VIOLATION segurado pela DLL). ⛔ `global.CloseActiveWindow` fecha a
  janela ativa do Qt — com bin encaixada seria a principal: não usar. RECORD: `MediaComposerApp.ComposerWindow` →
  `ComposerWindow.GetRecMon` → `MonPane.SetComposition(mob=<objeto>)` (foto conferiu; `MonPane.GetMob` lê).
  `global.LoadIntoMonitor` é clique na interface do Media Search (não serve).

### ⭐⭐ Trazer mídia para o 2021 sem gRPC: o Source Browser dirigido pelo ARO — `confirmado` (23:03–23:15)

O `LinkFile` do gRPC não existe no 2021; o submenu File › Input não se acha por nome (`GetMenuItemState` só vê o 1º nível).
O caminho que funcionou, todo por dentro:
1. `ABartender.SelectMenuItem(Tools, Source Browser)` — abre a janela.
2. ⛔⛔ **As funções `Qt*`/`Set*` acham o widget por `findChild(objectName)` DENTRO DA JANELA ATIVA DO MC**
   (`QApplication::activeModalWidget`/janela ativa, `exe+0xa00c00`) — com o MC em segundo plano, NÃO há janela ativa e
   tudo dá "Widget not found". Pôr a janela à frente (Win32: `AttachThreadInput`+`SetForegroundWindow`, o `frente` do
   piloto); o `global.MakeQtWindowActive(title)` não bastou. `GetActiveWindowTitle` confere.
3. Os nomes: `global.GetQtWidgetDescendants(widgetHierarchy="SourceBrowserWindow", recursiveSearch=1,
   inheritsClass="QWidget")` lista 194 widgets como `"<objectName>|<classe>"`; o objectName é o texto INTEIRO antes do
   `|` (ex.: `QRadioButton_m_linkBtn`, não `m_linkBtn`).
4. `global.SetSourceWindowPath(navigationPaneId="PathNavigationToolBar_m_pathBreadCrumb", path=<pasta>)` navega
   (`GetSourceWindowPath` confere). ⚠️ O `PathNavigationBar_m_currentPathBar` responde "is not a PathNavigationBar".
5. Selecionar o arquivo: `global.ClickAtCoordinates(xPoint, yPoint, clickButton=1, numClicks=1)` em coordenadas de TELA
   (clique sintético do Qt — o mouse do editor não se mexe). ⚠️ `SelectQtTableItem` recusa a `TextView`.
   `GetSourceBrowserWindowColumnText(viewId="TextView_m_textView", clipName, column)` acha a linha pelo nome (dá para
   conferir antes de clicar).
6. "Link": `ClickAtCoordinates` no botão `QPushButton_m_addToBinBtn` (destino = `BinPopupBox_m_targetBin`). ⚠️ O
   `QtWidgetLeftClick(widgetName)` no mesmo botão respondeu (coordenadas 727×632) e NÃO linkou.
7. Conferir: `BinWindow.GetAllMobs` → o objeto; `AComponent.GetName/GetLength`, `ATrackGroup.NumTracks` →
   `B01_MP4-H264`, 250 quadros, 3 trilhas (lab B01, mp4 H.264 de 10 s).
⚠️ A posição pelo próprio MC: `global.GetQtWidgetRect(widget=<objectName>)` (janela ativa) deu o Link em
left/right 681/773, top/bottom 619/646 e a `TextView` em 319–767 × 159–335. O X + a origem da janela nativa (559) =
o ponto que funcionou (1286); o Y NÃO (o clique certo foi 742 = 632 + 110, e a janela nativa começa em 214) — a
referência do Y é `pendente`. ⚠️ Falta: a posição das linhas/botão vir do próprio MC (hoje veio da foto) — `GetWindowRectangleByTitle`,
`GetQtWidgetRect`, `MapFromWidgetToGlobal` estão no catálogo. ⚠️ Nunca chamar sem argumentos uma função que AGE
(`ClickAtCoordinates`, `KeyType`, `QtWidgetLeftClick`) para "descobrir os argumentos": a sonda as executa.
Slots novos: `in[12]("nome")` = argumento booleano; `out[13](tabela, valor, nome)` = AddEnum; `out[20]` (pendente).

### ⭐⭐⭐ A SELEÇÃO DA TIMELINE lida por dentro no 2021 — `confirmado` (2026-11-30, 23:20, verificada contra o `.avb`)

O que o Mac 25.12 fazia, portado (comandos nativos da DLL + `aro_win.py ler_selecao`, **0,12 s**):
1. `MediaComposerApp.TimelineWindow` → o objeto da timeline.
2. `SEL`: a `TimelineWindow` chamada DIRETO — `vtable[139]()` = quantos (short), `vtable[138](i, NULL)` = o i-ésimo
   (índices lidos do `TLW_GetSelComponents` do 21.12.10, `exe+0x9fe614`, que chama `+0x458`/`+0x450`). **1-based**: com
   4 selecionados, i=0 deu NULO e 1..4 os quatro — o mesmo do Mac, e o wrapper do ARO (laço 0..N-1) perderia o último.
3. `LINKS`: `ameLibrary.dll!?VisitLinks@AComponent@@UEAAXP6AEPEAXEPEAVASourceClip@@@Z0@Z` (callback
   `uchar cb(void* ctx, uchar nivel, ASourceClip*)`, 0 continua) → cada `ASourceClip` →
   `?GetSrcMobID@ASourceClip@@UEAA?AU_aafMCMobID_t@@XZ` (retorno de 32 bytes pelo ponteiro oculto em RDX).
4. A sequência: `AComponent.GetParent` até o grupo de trilhas de **tipo 0** → `?GetMobID@AComposition@@QEBA?AU_aafMCMobID_t@@XZ`.
5. O MobID cru está na ordem `bytes_le` do pyavb (igual ao Mac): `str(MobID(bytes_le=…))`.
**Prova:** sequência de lab (V1: MP4 + MOV; A1/A2: MP4), laço com Alt pegando os 4 → `NUMSEL 4`; V1→`B01_MP4-H264`,
V1→`B01_MOV-PRORES`, A1/A2→`B01_MP4-H264`, a sequência `Untitled Sequence.01` — **os 3 MobIDs IGUAIS aos do `.avb`
lido pelo pyavb** (sem gRPC no 2021, o `.avb` é a fonte independente). `GetType` dá 1 vídeo / 2 áudio.
✅ **Segmento COM EFEITO (23:22):** Resize aplicado no segmento MOV pela Effect Palette → o selecionado vira outro
objeto (o efeito) e o `VisitLinks` desce até o `ASourceClip` → o master certo do MOV; a sequência continua achada
(subir até o grupo de **tipo 0**, não parar no primeiro grupo de trilhas — o efeito também é um). 0,14 s.
✅ **COLLAPSE (00:0x, 01/12):** V1 (MP4 + MOV com efeito) colapsada → 1 componente → os DOIS masters pelo
`VisitLinks`. ⚠️ Com 1 selecionado, `vtable[138]` devolve o mesmo componente em i=0 e i=1 (o cliente tira a duplicata).
✅ **EFEITOS EMPILHADOS:** no MOV, clipe → `EFF_TIMEWARP.MOTION_CTL` (o Motion Adapter do 25 → 23,976 que o MC põe
sozinho) → `EFF2_BLEND_FLIP_HORZ` (o selecionado) → master certo. `AComponent.GetEffectID` dá o ID de cada nível.
⚠️ O Flop arrastado com Alt sobre o Resize o SUBSTITUIU (não empilhou) no 2021 Windows.
⚠️ Os índices `[138]/[139]` são da build medida: o `SEL` recusa fora dela (trava `g_build_ok`).

### ⭐⭐ Levado ao serviço (01/12, 00:55) — o MESMO protocolo nos dois sistemas

A DLL do Windows fala o protocolo da dylib do Mac: `PING` → `PONG…`, `SELMOB` → `SEQ <cru>` / `MOB <cru>` (sem repetir)
/ `COUNT n`. ⇒ um cliente só (`_CICLO ASSIST/cicloassist/avid/aro.py`) para Mac e Windows; no Windows também
`comando(id)` (o `BroadcastNickNum`), `item_de_menu`, `injetar(pid)`, `versao_do_mc`, `caminho_do_projeto`.
Ferramenta MCP `selecao_da_timeline` (leitura): injetada pelo `aro.injetar` do serviço → laço com Alt nos 4 segmentos
→ "Untitled Sequence.01" + `B01_MP4-H264` + `B01_MOV-PRORES`, **0,01 s**. No 2021 os NOMES vêm das `.avb` da pasta do
`.avp` (pyavb; o ARO diz o caminho) e a API gRPC nem é tentada (`GetVersionInfo` major < 23) — tentá-la custava ~2 s.
✅ **Sem script nenhum (01/12, 01:05):** `aro.garantir()` — canal mudo + Windows + MC aberto com o exe na build medida
(`VERSIONINFO` 21.12.10.56256) + DLL presente → injeta e espera o `PONG` (≤ 8 s). Provado com o MC recém-aberto:
a ferramenta injetou sozinha e respondeu com os nomes em 4,8 s; as seguintes, 0,01 s.
⚠️ A rota `/mc/selecao-aro` do Conformar faz auto-teste CONTRA A API gRPC → no 2021 ela recusaria; trocar por
conferência no `.avb` é `pendente`.

### ⭐⭐⭐ IMPORTAR AAF no 2021 pelo DoCommand (01/12) — `confirmado` de ponta a ponta, sem clique real

- `BroadcastNickNum(1021)` ("Import Media…") com o MC em PRIMEIRO PLANO e uma BIN com o foco do Qt abre o seletor
  NATIVO "Select files to Import" (`#32770`, o antigo, com Video Resolution e drives). Em segundo plano, ou sem bin
  em foco, o comando volta calado. ⚠️ É síncrono: fica preso no modal até ele fechar (rodar numa thread).
- O caminho entra por mensagem (combo 1148 → Edit, `WM_SETTEXT`, `WM_COMMAND IDOK`) — sem teclado nem coordenada.
  `BL01_CORTE_SECO.aaf` (lab) → 1 sequência + 4 masters na bin, lidos pelo ARO (`BinWindow.GetAllMobs`,
  `AComposition.GetMobType` 1 = sequência, 2 = master). Repetido com `BL01_DUAS_TRILHAS.aaf` em 1,4 s.
- ⛔ **O MC importa na bin que tem o FOCO DO QT, não na que o ARO "ativou".** `AWindow.SelectAndShow` +
  `IsActiveWindow` = verdadeiro numa bin escondida/recém-criada, e o AAF caiu NOUTRA bin. Com a bin encaixada, a
  janela ativa do Qt (`GetActiveWindowTitle`) é a principal. Conferir as duas coisas antes do 1021, e recusar.
- ⛔⛔ **`global.BinWindowRectangle` dispara o assert "brHdl != NULL" (`BininMan.c:997`)** — com alvo sempre, sem
  alvo depois da 1ª vez (que deu o retângulo certo em tela). O assert é modal ("Create Report · Exit Application ·
  Continue · Debugger"); "Continue" seguiu sem dano visível. Não usar.
- `BinWindow.MoveClipsFromBinToBin(fromBinName, toBinName)` (superado pelo `MoveMob`, abaixo) move só o SELECIONADO ("No selected clip!");
  `BinWindow.SelectMob(mob=<objeto>, select=1)` seleciona (`in[10]` = argumento objeto); mas o mover não moveu
  (sem erro), nem com o MC na frente — `pendente` (passa por um caminho interno de arrasto, `exe+0xa7e298`).

- ✅✅ **MOVER ENTRE BINS: `BinWindow.MoveMob(mob, bin)` (2026-12-01, MC 21.12.10 Win)** — alvo = a `BinWindow` de
  ORIGEM, `mob` = o objeto do item, `bin` = a `BinWindow` de destino (as duas do `OpenOrCreateBinUsingName`). Por
  objeto: sem seleção, sem foco, sem clique, 0,04 s. Provado no `.avb` (pyavb, `user_placed`): master, sequência e
  vários de uma vez; o MC leva junto, ESCONDIDOS (`user_placed=False`), os mobs de que o item depende, e deixa na
  origem as cópias escondidas de que a origem ainda precisa. Erros em `OUT[19] ("mensagem", …)` ("mob already in
  bin", "Could not find mob in source bin", "Failed to add mob to destination bin"). `BinWindow.AddMob(mob)` existe
  (põe na bin-alvo; não medido).
  - ⛔ **Listar com `GetDisplayedMobs`, nunca com `GetAllMobs`:** este traz também os SourceMobs escondidos (o
    arquivo atrás de cada master) e as cópias de dependência; mover um SourceMob o deixa VISÍVEL no destino.
  - ⛔⛔ **Item que o destino JÁ guarda escondido sai DUPLICADO:** o MoveMob o marcou visível e a bin ficou com DUAS
    entradas do mesmo master no `.avb` (a ida e volta PROVA→IMPORT→PROVA de um master usado por uma sequência).
    Conferir `GetAllMobs(destino)` antes e recusar. Serviço: `cicloassist/avid/aro.py::mover_clipes` + ferramenta
    `mover_na_bin_do_media_composer_2021`.
  - A origem por `OpenOrCreateBinUsingName` CRIA bin vazia se o nome não existir: conferir o `.avb` na pasta do
    projeto antes.
- ✅✅ **EXPORTAR AAF: `BinWindow.ExportMob(mob, outputDir)` (2026-12-01, MC 21.12.10 Win)** — alvo = a `BinWindow`
  que TEM o item ("mob not in bin"), `outputDir` = pasta existente ("directory not found!"). Usa as Export Settings
  ATUAIS do MC (o nome do preset não garante o formato — conferir a extensão, como o `relink.exportar_aaf`). Medido:
  a sequência de laboratório → `<nome>.aaf` de 560 KB em 0,16 s, SEM diálogo, AAF de link (0 essências): a
  CompositionMob sai como cópia NOVA (MobID novo, nome `<nome>.Exported.01`), os MasterMobs com os MobIDs DA BIN.
  `BinWindow.ExportBin(exportFormat, outputDir)` só exporta ALE, AFE ou Tab. ⇒ o relink do Conformar no 2021 tem
  caminho: seleção (ARO) → `ExportMob` → reescrita do AAF → importar (`aro.importar` numa bin visível + `MoveMob`).
- ✅ **A seleção do Conformar no 2021** (`/mc/selecao-aro`, 2026-12-01): sem a API gRPC, o auto-teste é das BINS —
  a SEQ tem de ser `CompositionMob` e cada master tem de estar nas `.avb` do projeto (pyavb; o que falta faz um
  "Save All Bins" e uma releitura). A rota pede ao núcleo do Assist (`/nucleo/avid/aro/selecao`), que injeta a
  biblioteca se preciso. 0,17 s medido.
- ✅ **O FOCO DO QT NA BIN, POR DENTRO (01:20):** `global.QtWidgetLeftClick(widgetName="BinView", clicks=1)` — clique
  SINTÉTICO do Qt no primeiro `BinView` achado (o mouse não se mexe) — põe o foco no contêiner de bins; aí
  `AWindow.SelectAndShow(<bin>)` leva o foco do Qt à bin pedida (`GetActiveWindowTitle` = o nome, com "* " se suja).
  Bin que não é aba de um contêiner (a recém-criada "ARO IMPORT") não vem → a conferência recusa.
  `aro.importar([BL02_CORTE_SECO.aaf], "ARO 2021 LAB Bin")` com o MC ATRÁS do terminal: **2,4 s**, 1 sequência + 4
  masters na bin pedida (foto conferida). `widgetID` no `QtWidgetLeftClick` NÃO escolhe qual `BinView`.
- ✅ Ferramenta MCP `importar_no_media_composer_2021` (escreve → portão; conferência antes do cartão): BL04 e BL01
  pelo assistente, 2,4 s cada. ⚠️ `BinWindow.GetAllMobs` dá MAIS DE UM objeto por clipe (2 por master): contar os
  novos pelo nome, só entre os novos. ⚠️ Reimportar um AAF do mesmo material cria só o que falta (o MC reaproveita o
  master de MobID já presente: BL01 de novo → 3 itens, não 5).
- `global.MakeWindowActive(windowTitle, force)` e `makeManagedWindowActive(winTitle)` não acharam a bin ("Cant find
  Managed Window"). `BinContainerWindow.SelectBinContainerRow(viewID, itemToSelect, clicks, mouseButton, winTitle)`
  é o clique na lista do contêiner — falta o `viewID` (o widget da lista). É o candidato para dar o foco.

⭐⭐ **Os `nicknum` do 2021 SÃO os IDs do `DoCommand` do 25.x** ([docommand-comandos.md](dados/docommand-comandos.md)):
1004 Save All Bins, 5075 List Tool, 1910 Console, 1002 Open Bin, 1172 Close Project, 1010 Exit… — o catálogo do banco vale.
⭐⭐⭐ **O DoCommand POR NÚMERO do 2021: `AApplication.BroadcastNickNum(nickNum)`** (alvo = `global.GetApplication`) —
SÍNCRONO (`AvUIshell20.dll!AApplication::BroadcastNickNum`). Medido em 01/12: 6251 (Collapse) com os segmentos
selecionados colapsou; **1030 (Undo) desfez com o MC ATRÁS do terminal**. ⇒ os 724 IDs do catálogo, sem foco.
⚠️ Mas `AApplication.PostNickNumEvent(nickNum)` **não agiu** — nem em segundo plano nem com o MC na frente: ele só põe o número numa fila
(`app+0x1d8`, `AvUIshell20.dll!AApplication::PostNickNumEvent`), a fila foi consumida e nada aconteceu (1004 e 5075).
Provável: o mesmo "só age na janela ativa" do `DoCommand` do 25.x (INDEX, 2026-08-21). ⇒ **use o `SelectMenuItem`**.

O catálogo tem muito mais por medir: `TimelineWindow.GetSelComponents` e `AComponent.*` (a seleção, como no Mac),
`BinWindow.GetAllMobs/GetSelectedMobs/AddMob/MoveClipsFromBinToBin/ExportBin`, `MonPane.SetTCVal/GetBlueBarPos`
(a agulha), `global.SetQFileDialogPath`, `DismissManagedDialog`, `GetModalWindowTitle`, `QtWidgetLeftClick`, `KeyType`,
`AApplication.Exit`, o Lua embutido (o exe traz tabelas da biblioteca padrão do Lua).

## Armadilhas medidas

- ⭐⭐⭐ **SAIR DO MC SEM FOTO (2026-12-01, 21.12.10):** `WM_CLOSE` (PostMessage) na janela principal = o Exit: a pergunta
  "Leave the application?" nasce em 0,5 s (janela NOVA do MC, 238×117, título "Avid Media Composer") com o **Leave EM
  FOCO**; foco nela + ENTER (tecla real) → MC fora em ~10 s, "exit normally" no EVENTLOG. Feito em
  `cicloassist/avid/abrir.fechar()` (regra absoluta do autor: a pergunta vem SEMPRE; nada de esperar e fotografar).
- ⚠️ Três `FatalAbort Assertion failed: normalCaching || smallCaching` (`CoreWinFileLocator.c:1426`) no EVENTLOG às
  09:26 de 2026-12-01, durante a navegação do Source Browser pelo ARO — SEM diálogo na tela e sem queda (o MC seguiu e
  saiu normal depois). Registrado; causa não isolada.
- ⛔ **Um diálogo do MC 2021 ("Leave the application?") NÃO aceita clique por mensagem** (o 24.6 aceitava os de
  abertura): só com foco + clique real. O "Continue" do trial e o OK da licença aceitaram por mensagem.
- ⚠️ O `srv[3]` (log do MC) chega a cada ~16 ms para sempre: não registrar tudo.
- ⚠️ A DLL carregada fica presa ao MC (o link da recompilação falha com LNK1104): recompilar = fechar o MC. O servidor
  do MC guarda ponteiros para a nossa vtable — descarregar a DLL com o MC vivo o derrubaria.
- ⚠️ `OpenOrCreateBinUsingName` com o argumento errado (`binName`) criou uma bin chamada "1".
- ⚠️ Injeção é a parte "visível com desconfiança por TI/antivírus" (CreateRemoteThread). Instalar a DLL no caminho fixo
  da Avid (admin uma vez) é o caminho limpo de produto; a injeção é a ferramenta de dev e o plano sem admin.

## 🆕 O arrasto do MC 2021 nas três telas do Ciclo Assist (2026-12-01, MC 21.12.10, pilotado)

- O MobID vem do `asset-list-extended+json` (arrastar.md); o NOME, que o 2021 não dá por API (`GetMobInfo`), sai das
  `.avb` do projeto pelo pyavb (`aro.mobs_nas_bins`): ~1,5 s no PRODUCAO-A (98 bins), só leitura, sem salvar.
- ✅ Carta Aberta (o `/carta/mandar` lê as bins do disco): a `PRODA_CORTE.00.2` real, 1187 segmentos, 109 masters.
- ✅ Assistir (chat): o chip "SEQUENCE PRODA_CORTE.00.2". ✅ Conformar: "PRODA_CORTE.00.2 · sequência · arrastada da bin".
- ✅✅ **A Carta → o MC 2021, os dois caminhos** (2026-12-01, 20:34–20:56, MC 21.12.10, `confirmado`, Ciclo Assist
  `12c195a8`). A montagem usa `CreateClipsFromAvidMediaFilesFolder` e o fim `CopyBinItems`/`SetMobInfo`/
  `GetListOfWindows` — nenhum existe sem a API. O que os substitui, medido com a `PRODA_CORTE.00.2` (866 planos, 109
  masters, 260 arquivos OP-Atom do `Avid MediaFiles`):
  - **Mídia GERENCIADA = um AAF de masters** (`pyaaf2 link_external_mxf` de cada OP-Atom, uma importação por pasta) +
    `aro.importar` na `_MIDIAS`: o master entra com o **UMID de material do MXF** = o MobID que já existe no projeto
    (109 de 109 pelo MobID, 0 offline). Diferente do `CreateClips`, NÃO traz os outros masters que usam os mesmos
    arquivos (nenhum "que sobra"). ⛔ A trava do crash de 31/10 vale: só pasta com `msmMMOB.mdb` mais novo que os MXF.
  - **O fim = `BinWindow.MoveMob` da SEQUÊNCIA** da `_SEQ` para a bin do editor: os masters vão JUNTO, ESCONDIDOS (os
    109; a `_SEQ` fica vazia). Sem cópia, sem `.Copy.01` a renomear. Depois, com a bin fechada, o pyavb deixa à vista
    só o offline. ⭐ Importar a MESMA timeline de novo na mesma bin: 2 sequências à vista, 109 masters, **0 entradas
    repetidas** (a duplicata medida às 09:15 é ao mover um MASTER que o destino já guarda escondido — aqui só a
    sequência se move). ⚠️ A sequência que sai da `_SEQ` sai do Record: recarregar (`carregar_no_record`) no fim.
  - Botão "Importar para o Media Composer": 80–86 s de ponta a ponta (a mídia, ~55 s, é a maior parte).
  - **ARRASTO de um AAF solto numa bin do 2021** (o `CF_HDROP` do shell que a janela da Carta arrasta): o MC aceita
    (`DoDragDrop` → `DRAGDROP_S_DROP`, efeito COPY) e importa na bin sob o ponto, que ganha `*`. ⛔ Mas o `.avb` só
    vai ao disco com um **"Save All Bins"**: sem `GetBins`/`GetListOfWindows`, o envelope é achado salvando e lendo só
    as `.avb` com data DEPOIS do soltar — 1 bin, ~2 s depois da soltura. Do soltar à timeline no Record: 83,5 s.
  - O resto da montagem no 2021 (21:00–21:10, `confirmado`): **o arquivo LINKADO** (o `LinkFile` pelo Source
    Browser; C04 v1, 27 planos: 8 pelo MobID + 1 linkado, 0 offline, 27–36 s) e **o master OFFLINE à vista**
    (PRODA_CORTE de outra Carta: 107 online escondidos + 2 offline à vista com nome acentuado, 96 s, 0 repetidos).
  - ⛔⛔ **O clique sintético do Qt (`ClickAtCoordinates`) vai a QUEM ESTÁ POR CIMA no ponto**, não ao widget do MC:
    com a Carta FIXADA no topo cobrindo metade do Source Browser, o clique na 1ª linha caía nela — a seleção vinha
    vazia ("QTreeView has no model or there is no selection") e o master virava offline. Conserto: as janelas do app
    saem da frente durante o link (`espaco.tela_livre`) e o ponto é conferido (`WindowFromPoint` → raiz do MC) antes
    de clicar. Vale para TODO clique sintético do ARO.
  - O Source Browser fecha por `WM_CLOSE` na janela dele em 0,3 s, sem diálogo (o link o deixava aberto). Só se fecha
    o que o link abriu.
- ⛔ O ESCRITOR (Conformar `translate.build_avb`, não o MC): a trilha do master pode ser um `SourceClip` DIRETO, sem
  `Sequence` (o room tone `.wav`, 1 de 109). Somar `components` dava 0 e o clamp do OUT aparava cada clipe dele a 1
  quadro: A6/A7 terminando em 70 606 em vez de 38 150. Estava também na importação de 30/11 no **MC 24.6, que o
  escondeu** (manteve o comprimento declarado); o 21.12 mostrou. Banco `protocolos/avb/estruturas.md`.
