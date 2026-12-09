---
name: ciclo-contribuir
description: Devolver ao KIT ABERTO DOS NLEs o que se aprendeu nesta máquina — generalizar e anonimizar, mostrar à pessoa exatamente o que vai sair, passar a varredura e enviar como relato na quarentena (contribuicoes/) ou como issue, só com o "pode enviar".
when_to_use: Quando se descobriu algo que vale para outras pessoas (uma versão de programa, um formato, um defeito, um contorno) e a pessoa topa contribuir; quando ela pedir "manda isso para o kit"; quando uma investigação travou e vale pedir ajuda a quem souber mais.
---

# Contribuir: generalizar, mostrar, enviar

⛔ Nada sai sem o "pode enviar" da pessoa, depois de ela ver o conteúdo final. Contribuir é opcional.

## 1. Generalizar e anonimizar

- Tire nome de cliente, de produção, de pessoa, de máquina e de usuário; caminhos pessoais (troque por
  `<pasta da mídia>`, `<projeto>`); e-mails; nomes de arquivo que identifiquem o trabalho.
- Mídia, projeto de NLE e foto de tela de trabalho real **não vão**. Se o caso precisa de um arquivo, reproduza-o com
  uma receita do laboratório (skill `ciclo-laboratorio`) e mande a receita.
- ⭐ Exceção que VAI: a foto de uma **janela de aviso do programa**, ensinada à vigia do app (o `.npy` e a entrada do
  `catalogo.json`; ver "As janelas de aviso" no `AGENTS.md`). Antes, apague da foto qualquer nome de projeto, arquivo,
  pessoa ou máquina, pintando a linha com a cor do fundo. Abra a foto e confira com os olhos, além da varredura.
- Diga o que se mediu, como, com que confiança (`confirmado` / `inferido` / `hipotese`), em que versão do programa e em
  que sistema. O que não se mediu é dito como não medido.

## 2. Escolher o caminho

- **Relato com arquivos** (o texto, o código que gerou, o teste sintético) → um pull request que cria SÓ
  `contribuicoes/<AAAA-MM-DD>-<assunto>/` (um `RELATO.md` com o modelo de `contribuicoes/LEIA-ME.md`, e os arquivos).
  Uma verificação automática recusa o pull request que mexer fora dessa pasta.
- **Relato sem arquivo, ou uma dúvida aberta** → uma issue com o modelo "relato de campo" ou "investigação aberta".
- ⭐ **Sem conta no GitHub** (ou a pessoa prefere não usar) → a MESMA pasta `contribuicoes/<AAAA-MM-DD>-<assunto>/`, enviada
  pela caixa de entrada do kit: `python3 ferramentas/enviar_sem_github.py contribuicoes/<pasta>`. Vai só TEXTO: o
  `RELATO.md`, o código e os testes como texto, e um `JANELA.txt` com a janela de erro descrita (programa e versão,
  sistema, título, o texto exato, os botões, o que foi apertado, o tamanho). Da tela, no máximo UM print da janela de
  erro, recortado só nela (`--print janela.png`, PNG/JPEG até 600 KB), conferido com os olhos. A caixa não recebe a
  identidade de quem envia: o crédito é a linha `Crédito:`.

## 3. Perguntar sobre o crédito

Pergunte à pessoa, com estas opções, e anote a resposta na linha `Crédito:` do `RELATO.md` e do pull request:
- **Com o @ do GitHub** (`Crédito: @usuario`) — aparece nas "Últimas atualizações" da página e no `NOVIDADES.md`, com
  link para o perfil, quando a contribuição entrar no kit;
- **Com um nome** que ela escolher (`Crédito: Nome Sobrenome`, ou um apelido);
- **Anônima** (`Crédito: anônimo`) — não é citada nos créditos.

Seja honesto sobre o limite: o pull request (ou a issue) sempre mostra a conta do GitHub que o abriu. Quem não quer nem
isso usa a caixa de entrada (`ferramentas/enviar_sem_github.py`): ela não recebe conta nem nome, só o que estiver no relato.

## 4. Mostrar e conferir

1. Rode `python3 ferramentas/varredura.py contribuicoes/<pasta>` (segredos, caminhos pessoais, e-mails, mídia,
   tamanho) e resolva TODO apontamento.
2. Mostre à pessoa o conteúdo final, arquivo por arquivo (não um resumo), e pergunte se pode enviar.

## 5. Enviar (com o "pode enviar")

- **Sem GitHub:** `python3 ferramentas/enviar_sem_github.py contribuicoes/<pasta>` mostra o resumo do que vai sair (e
  roda a varredura); com o "pode enviar", o mesmo comando com `--pode-enviar` (e `--print janela.png`, se houver). Guarde o
  `id` que ele devolve (fica em `ENVIO.json`) e diga à pessoa como acompanhar: `--acompanhar <id>` mostra recebido,
  em revisão, entrou ou recusado (com o motivo).

- **Com GitHub:** precisa de uma conta no GitHub (a pessoa cria; você não cria contas). Com o `gh` instalado e logado: fork do kit,
  um ramo, o commit SÓ da pasta da contribuição (mensagem começando por `adicionado:`), o pull request com o modelo.
- Sem o `gh`: prepare a pasta e o texto e guie a pessoa no site do GitHub, passo a passo.
- Diga onde ficou (o endereço do pull request ou da issue) e que um mantenedor vai reproduzir no laboratório antes de
  entrar no banco — e, se ela quis crédito, que o nome aparece quando entrar.
