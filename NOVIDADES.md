# NOVIDADES

O que mudou no kit, do mais novo para o mais antigo, em linguagem de quem edita. A skill `ciclo-novidades` lê este
arquivo para resumir à pessoa o que chegou desde a última vez. O histórico completo está nos envios do GitHub (cada um
começa por `adicionado:`, `corrigido:` ou `mudado:`) e na seção "Últimas atualizações" da página.

## 2026-11-29 — a timeline do Media Composer inteira no Premiere 2023

- **Adicionado:** a espera do Premiere com porcentagem real. Quando o Premiere importa uma timeline ele parece travado
  (26 a 60 s sem atender clique) e não mede progresso nenhum por dentro; o app descobriu, com engenharia reversa, que
  quem trabalha é um Premiere invisível que ele abre na hora, e conta de fora quantas mídias ele já conferiu ("14 de
  56"). Uma janela pequena por cima do Premiere mostra a etapa, a barra e o relógio, e some no fim (Mac; no Windows,
  só o relógio por enquanto).
- **Corrigido:** no Premiere 2023, a timeline de um corte de curta chegava só com as mídias (o erro "'NoneType' object
  is not iterable"); sons que estavam no disco sumiam; o título editável e os fades dele ficavam de fora; o plano sem
  mídia sumia da timeline. Agora o corte inteiro entra: o título como gráfico editável com os fades, a correção de cor
  do Media Composer como ProcAmp + Lumetri, e o plano sem mídia como "Arquivo offline" do próprio Premiere, no lugar.
- **Adicionado:** depois de importar, a pasta da Carta fica oculta no painel Project (o "Hide" do Premiere), menos o
  que ficou offline — para o editor achar o que não ficou online.
- **Adicionado:** o app e os agentes operam a Carta por API/MCP, sem a tela (a "porta"), e toda operação longa tem
  barra de andamento e um botão de pânico para cancelar.
- **Adicionado no banco:** como o Premiere importa uma timeline por dentro (o Dynamic Link e o Premiere invisível),
  o "Arquivo offline" que o 2023 grava, o nome da Cross Dissolve no 2023, e onde o Premiere guarda o "Hide" dos itens.
- **Corrigido:** remover uma bin na Carta deixa registro de quem removeu, o quê e quando.

## 2026-11-25 — o primeiro retorno da comunidade

- **Corrigido:** a bancada do Media Composer roda no Mac (a API: preset, export, import, montar sequência). O cliente da
  API vem do app aberto (`ciclo-assist-kit-nle`, clonado dentro do kit); abrir o programa e criar projeto pelo piloto
  segue só no Windows, e a bancada diz isso em vez de quebrar.
- **Corrigido:** um teste do laboratório lia o ffprobe em CSV e falhava com o ffprobe 9.0.2, que repete a linha do
  stream; agora lê em JSON.
- **Adicionado:** crédito para quem colabora. Antes de enviar uma contribuição, o seu Claude pergunta se você quer
  aparecer (o @ do GitHub ou um nome) ou ficar anônimo; quando ela entra no kit, a página mostra "com a colaboração
  de…" ao lado da mudança.
- **Adicionado:** o robô da máquina limpa — a cada envio (e toda segunda), um Mac e um Windows recém-criados pelo
  GitHub instalam o ffmpeg, ligam as skills, geram e conferem a mídia sintética e rodam os testes do zero, com o
  Python 3.9 e o 3.12. Pega instrução quebrada antes de uma pessoa tropeçar nela.
- **Corrigido:** na página, a data das últimas atualizações invadia a etiqueta ao lado (agora "25 nov. 2026").
- **Mudado:** o README diz em que máquinas o kit é testado. Mac Intel: não temos máquina — o que se sabe dele vem da
  comunidade.
- Os testes do laboratório que falhavam sem os arquivos de referência (relato de 24/11) já tinham sido resolvidos no
  envio de 25/11 (os projetos e máscaras sintéticos do laboratório entraram no kit).

## 2026-11 — a primeira versão

- **Adicionado:** o banco dos NLEs (formatos AAF, XML, OTIO, EDL, ALE, AVB, PRPROJ, DRT, DRP, FLE, BLG; as APIs e o
  ambiente de cada programa, no Windows e no macOS), o piloto com o vigia, o laboratório de mídia sintética, as skills
  do kit e a quarentena de contribuições.
- **Adicionado:** a página do kit e a porta de entrada (`COMECE-AQUI.md`).
- **Adicionado:** o app aberto Ciclo Assist, em repositório próprio (`ciclo-assist-kit-nle`), clonado dentro do kit.
