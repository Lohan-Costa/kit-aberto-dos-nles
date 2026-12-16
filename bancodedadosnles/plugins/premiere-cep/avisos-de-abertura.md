# Premiere: os avisos que sobem ao ABRIR depois de uma queda — e como saber ANTES

> Medido no **Premiere Pro 2027 (27.x), macOS 15.6.1 (24G90), Mac mini, 2026-12-13** (Ciclo Assist, projeto PRODUCAO-P).
> Windows: `pendente`. Outras versões: `hipotese` (o Recovery Mode é do redesenho DVAPR-4241181; o 25/26 têm a mesma
> chave no plist, vazia — não medido se mostram o mesmo aviso).

Pedido do autor: "mais importante que saber lidar com as janelas é saber QUANDO elas sobem". Duas janelas apareceram
juntas na abertura de 13/12 e **nenhuma estava no catálogo nem no banco**.

## 1. A faixa VERMELHA — o Recovery Mode do Premiere (confirmado)

![faixa](dados/avisos-de-abertura/recovery-toast-27.png)

"Premiere quit unexpectedly while a project was open." · **Reopen** · **×** (com vários: "…while @0 projects were open").

- **O que é** (strings do binário, `$$$/Premiere/Frontend/DocumentManager/OpenRecoveryProjectsPrompt/*`; símbolos):
  `FE::DocumentManager::Startup` → `GetRecoveryProjectStatesFromLastTime` → `GetRecoveryProjectStateForCandidate`
  (`RecoveryProjectInfo`) → `AsyncConsiderShowingAvailableRecoveryProjectsToast`. Abrir pela faixa = `via:recovery-mode`.
- ⭐⭐ **A FONTE (o que prevê a faixa):** `~/Library/Preferences/com.Adobe.Premiere Pro.27.0.plist`, chave
  **`RecoveryOpenProjectInfos`** = string JSON, uma entrada por projeto ABERTO:
  `[{"mProjectPath": ".../X.prproj", "mProjectRecoveryPath": ".../Adobe Premiere Pro Auto-Save/RecoveryProjects/X--<uuid>.prproj", "mProjectAutoSaveDirectory": ".../Adobe Premiere Pro Auto-Save"}]`.
  O Premiere a enche ao abrir um projeto e a esvazia (`""`) ao fechá-lo limpo. Morreu com ela cheia → na próxima
  abertura a faixa sobe. Regra: **Premiere FECHADO + `RecoveryOpenProjectInfos` não vazia = a faixa vai subir.**
  (No 25.0 e no 26.0, fechados direito: `""`.)
- **Medido (3 aberturas):**
  | abertura | lista antes | resultado |
  |---|---|---|
  | sem projeto na linha de comando (1ª de 13/12, lista de uma queda antiga) | cheia | faixa ✅ |
  | `kill -9` com o PRODUCAO-P aberto → reabrir COM o PRODUCAO-P na linha de comando | cheia (o próprio PRODUCAO-P) | **sem faixa** |
  | `kill -9` → reabrir SEM projeto (`open -a`) | cheia | faixa ✅, **~2 s** depois do lançamento, ANTES da tela inicial |
  ⇒ abrir pela linha de comando o MESMO projeto da lista não mostra a faixa (`hipotese` para projeto DIFERENTE).
- **Ela não some sozinha** (ficou 1,5 min parada). Na 1ª vez ela sumiu quando o diálogo do macOS (§2) foi respondido e
  o projeto abriu pela ponte — qual dos dois a tirou, não medido.
- **O × esvazia a lista** (`RecoveryOpenProjectInfos` → `""`): fechar a faixa é ESQUECER a recuperação. O Reopen abre
  a cópia de `RecoveryProjects/` (que pode ser OUTRO projeto, o que caiu) — nunca escolher pelo editor.
  Gesto do autor: ×.
- **Como o piloto a vê:** janela do processo Premiere SEM título, **camada 101**, 492×49 (escala 1), centrada embaixo
  (`ret` (714, 900, 1206, 949) num 1920×1080). ⛔ **Não aparece na acessibilidade** (só o diálogo do §2 aparece) e
  ⛔ **`olhos.janelas()` do piloto não a lista** (`_CAMADAS_DE_JANELA = (0, 3, 8)`): o vigia nunca a veria. Ver por
  `_todas_cg()` filtrando o pid. O × fica a (465, 24) da faixa — clique de mouse (Premiere na frente, `lsappinfo front`).
  A foto da janela (`screencapture -l`) sai mesmo com o Terminal por cima.

## 2. A janela CINZA — a restauração de janelas do macOS (confirmado o que é; o gatilho, inferido)

![dialogo](dados/avisos-de-abertura/macos-reabrir-janelas.png)

"Na última vez que você abriu Premiere, ele foi forçado a encerrar durante a reabertura das janelas. Deseja tentar
reabrir essas janelas novamente?" · **Não Reabrir** · **Reabrir**.

- É do **AppKit** (o texto vem no idioma do SISTEMA, pt-BR, com o Premiere em inglês): a restauração de estado do macOS
  (Saved Application State) pergunta quando o app morreu DURANTE a reabertura das janelas na abertura anterior.
- **Como o piloto a vê:** a ÚNICA janela do Premiere na acessibilidade (`AXDialog`, 288×296), com os botões por NOME —
  responde-se sem mouse nem foco:
  `tell application "System Events" to tell (first process whose unix id is <pid>) to click button "Não Reabrir" of window 1`
  (o nome muda com o idioma do macOS: em inglês, "Don't Reopen" — `hipotese`). Gesto do autor: **Não Reabrir**.
- Prever: `pendente`. `~/Library/Saved Application State/` estava VAZIA antes e depois (o macOS apaga o estado com o
  "Não Reabrir"); os dois `kill -9` de 13/12 NÃO a reproduziram (a queda não foi durante a restauração). Evitar:
  `open -a … --args -ApplePersistenceIgnoreState YES` desliga a restauração naquela abertura (`hipotese`, não medido).

## 3. Para quem abre o Premiere (o app, o piloto) — FEITO em 13/12 (autor: "pode")

- **Ciclo Assist** (`cicloassist/premiere_avisos.py`, chamado pela espera de `premiere_app.abrir`): lê a lista antes de
  lançar; na espera da ponte, responde o diálogo do macOS pelo nome do botão e a faixa pelo × (o Premiere à frente,
  conferido pelo `lsappinfo`); uma tentativa por janela; o resultado volta em `avisos_na_abertura`. ✅ PROVADO
  (13/12, 2027, Mac): queda com o PRODUCAO-P → `abrir_programa` de um projeto NOVO → a faixa subiu aos ~10 s da
  sentinela, o app a fechou (×), `RecoveryOpenProjectInfos` → `""`, projeto criado. O diálogo do macOS: só testes
  de unidade (não reproduzido).
- **Piloto da família**: `olhos_macos.janelas(processo)` inclui a faixa (camada 101 E formato de faixa — a 101 é
  também a dos MENUS, que ficam de fora) como aviso; o catálogo `premiere` tem as duas janelas; `agir` com
  `frente_do_app` (a faixa não aceita foco: o app vai à frente e confere-se o pid da frente).

### O que vale para qualquer um

1. Antes de lançar: ler `RecoveryOpenProjectInfos` → se cheia, ESPERAR a faixa (camada 101) e respondê-la (×) — ou
   abrir pela linha de comando o mesmo projeto, que não a mostra.
2. Durante a abertura: vigiar as camadas 0/3/8 E 101 do pid, e a acessibilidade (`AXDialog`).
3. Foto antes e depois; o título da janela principal diz o projeto aberto.
