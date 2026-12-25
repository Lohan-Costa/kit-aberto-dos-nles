# NOVIDADES

O que mudou no kit, do mais novo para o mais antigo, em linguagem de quem edita. A skill `ciclo-novidades` lê este
arquivo para resumir à pessoa o que chegou desde a última vez. O histórico completo está nos envios do GitHub (cada um
começa por `adicionado:`, `corrigido:` ou `mudado:`) e na seção "Últimas atualizações" da página.

## 2026-12-25 — o Ciclo Assist atualizado, com consertos de segurança: atualize

Vale para quem usa o app (`ciclo-assist-kit-nle`): entre na pasta dele e rode `git pull`; depois abra o app de novo e
refaça a ponte do Premiere em ⚙ › Integrações.

- **Segurança:** cada parte do app prova quem é antes de receber a senha interna, e a ponte do Premiere também confere;
  caminho de rede escrito por outra pessoa numa Carta é recusado antes de ser tocado; o cartão de aprovação mostra tudo
  o que vai rodar; os ambientes dos módulos só instalam pacotes conferidos. O que se aprendeu está na seção 15 de
  `bancodedadosnles/seguranca/README.md`.
- **Adicionado à Carta:** a transcrição e a análise visual de cada clipe, e a **busca** pelo que foi dito, por palavra e
  por frase na imagem; a Carta montada a partir dos **arquivos brutos** da produção; a **timeline do Premiere**; e a
  mídia preferida (convertidos ou originais) por programa.
- **Adicionado:** o **Media Composer 2021** na Carta e na receita de preparar a diária; abrir e fechar o Media Composer e
  o Premiere pelo app no Mac; e, no Windows, a frase escrita num aviso que o app não conhece.
- **Corrigido:** a aba Conformar que abria bloqueada; o Sincronizar que podia montar em outro projeto; clipes de câmera
  um por baixo do outro no Premiere; e fechar o app com um trabalho em andamento, que agora avisa e deixa escolher.
- **Ainda sem prova ao vivo:** a frase do aviso desconhecido e o cancelamento da pesquisa da Adobe no Premiere.

## 2026-12-24 — o piloto confunde menos os avisos, e o que está escrito num aviso desconhecido

- **Corrigido no piloto:** "Effect does not apply" passava por "Leave the application?" no Media Composer, porque as duas
  janelas são escuras, pequenas e parecidas. Agora o piloto compara o **desenho** da janela, e não só a média da foto.
- **Adicionado ao banco:** como **ler o texto de uma janela sem modelo nenhum**, com o leitor do próprio Windows ou do
  macOS: quanto demora, por que ampliar a foto 2× antes, e os enganos de cada um ("OK" lido como "0K"). Serve para dizer
  ao editor o que está escrito num aviso que ninguém conhece; para clicar, a foto da janela continua melhor.
- **Adicionado ao banco (Media Composer, Windows):** a pasta que a tela **Select Project** mostra mora no registro do
  Windows; abrir pelo `.avp` não pula essa tela; fechar a tela equivale ao Quit; e, no 21.12, a barra de carregar pode
  ficar na tela com o projeto já aberto.
- **Adicionado ao banco (Premiere):** **que mídia um projeto usa de verdade** — a maior parte dos caminhos dentro do
  `.prproj` é histórico e cache, não uso. E, por script, nunca esvaziar a sequência ativa supondo que é a recém-criada.
- **Adicionado à matriz Windows × macOS:** o `rclone` baixando do Google Drive **perde arquivos de nome repetido sem
  avisar**; o espaço livre lido errado no Mac em disco muito grande; trocar um arquivo que outra parte do programa está
  lendo falha no Windows; um caminho de rede só "consultado" já procura o servidor; porta local fechada leva 2 s para recusar.

## 2026-12-18 — os quatro relatos de 16/12 entram no banco, e o Final Cut ganha a sua pasta

- **Adicionado ao banco (relatos de colaboradores, ainda não repetidos no laboratório):**
  - **Resolve → Media Composer:** o AAF exportado da timeline deixa a imagem offline; o AAF gerado junto com o render
    deixa tudo online. A caixa "Use unique filenames" é a que põe o `V1-0001_` no nome. Crédito: @sergioazev.
  - **Windows 11:** o Python 3.14 derruba a API do Resolve (use o 3.13), e a queda do B06 acontece também no Windows.
    O Media Composer 2024.12.7 importa pela API mantendo L/R separados, onde o Premiere e o Resolve juntam. Crédito: @marcelodaros.
  - **Final Cut Pro 13:** nova pasta `plugins/final-cut/`, a primeira de um programa sem API de edição. Ele é usado por
    fora, por FCPXML. Crédito: @alfbarros.
  - **Media Composer 2024.12.7:** export H.264 pela API; o alpha do PNG tem de entrar invertido no Matte Key; e o
    `SetPosition` só anda pelo número do quadro. Crédito: @marcelodaros.
- **Corrigido:** as duas imagens da nota dos avisos de abertura do Premiere agora aparecem no kit público.

## 2026-12-16 — a arte com alpha montada por fora no Media Composer, e o merged em lote no Premiere

- **Adicionado ao banco:** no **Media Composer 2021**, uma **promo montada por fora**, num `.avb` escrito sem abrir a
  timeline: a chamada, a vinheta e as artes com alpha em **Matte Key**, cada arte num segmento só, na forma que o próprio
  MC grava. O que derruba a arte (MPEG de GOP longo dentro do Matte Key: troque por DNxHD) e um master com o **mesmo
  nome** da vinheta em outra bin, que fez a timeline apontar a mídia errada.
- **Adicionado ao banco:** arte em **ProRes 4444 linkada** no MC 2021 mostrava `std::exception` no monitor, mesmo com o
  MC recém-aberto. **Abrir a janela Source Settings de uma delas destravou todas** — e nada foi gravado na bin que
  explique. Antes de concluir que o link não serve, abra a Source Settings de um clipe e olhe de novo.
- **Adicionado ao piloto:** ao abrir o MC em modo de avaliação (trial), a janela do trial vem **seguida de uma
  confirmação**. O piloto olha cada janela nova da abertura, em vez de esperar a tela de projetos às cegas.
- **Adicionado ao banco:** no **Premiere**, o merged em lote pelo menu (com In Points da timeline revisada), por que o
  merge por In Points corta a imagem antes da sincronia, e que renomear um merged na timeline vai ao clipe de dentro,
  que a API não enxerga. A API nova (UXP) do 27.0 também não funde merged.
- **Adicionado ao banco:** o **Premiere 2027 no Mac** depois de uma queda: a faixa do Recovery Mode e o diálogo de
  recuperação, previstos antes de abrir; e um projeto do Premiere salvo no Mac e aberto no Windows com a mídia no mesmo
  disco externo: tudo offline, e o `changeMediaPath` religa.
- **Mudado:** a **varredura** do kit também acha texto escondido (caracteres invisíveis, comentários e blocos ocultos)
  no que chega em `contribuicoes/`.

## 2026-12-12 — o merged sobre WAV no Premiere, e um conserto no Conformar

- **Adicionado ao banco:** como o Premiere grava o **merged sobre um WAV de vários canais** que ele mesmo importou (um
  canal por clipe, e o canal de cada trilha escolhido por um mapa em diagonal), e como um plano de merged aparece
  **numa timeline** (ele aponta a mídia, não a sequência do merged). Quem lê um merged desses tem de pegar o clipe certo,
  senão o canal 1 toca em todas as trilhas.
- **Adicionado ao banco:** no **Media Composer**, mover para outra pasta uma bin que ele ainda tem aberta faz aparecer
  "Failed to save bin" em fila, uma vez por bin, e a API trava atrás dos avisos: feche cada bin pela API antes de mover.
  E o nome que o MC dá ao master num **LinkFile** fica na memória dele: só a API o troca.
- **Adicionado ao banco:** no Mac, o **Premiere devolve o caminho do projeto com o acento decomposto** (NFD); compare
  normalizando, senão o projeto aberto não é achado.
- **Corrigido no app:** no Conformar, **dois sons (ou duas imagens paradas) com o mesmo nome e conteúdo diferente** nas
  pastas indicadas derrubavam o relink. Agora eles vão para a sua escolha, como todo empate.

## 2026-12-09 — o app no Mac com o ffmpeg 9, e uma instalação sem tropeços

- **Corrigido:** com o **ffmpeg 9**, o app não conseguia mais extrair quadros nem reconhecer um arquivo convertido pela
  imagem: o ffmpeg 9 deixou de aceitar uma opção antiga (`-vsync`). O app passou a usar a que a substitui
  (`-fps_mode passthrough`), que dá o mesmo resultado, quadro a quadro, no ffmpeg 8 e no 9.
- **Corrigido:** a **instalação no Mac** a partir do kit:
  - o app se acha pelo próprio código, com qualquer nome de pasta, e não exige mais a pasta `_CICLO ASSIST`;
  - os ícones que a compilação da janela pede vêm junto;
  - o `ABRIR-APP.command` acha o Rust instalado pelo Homebrew;
  - o README diz como criar os ambientes dos módulos Sincronizar e Conformar (`tools/preparar_modulos.py`) e que os stubs
    da API do Media Composer já vêm prontos.
- **Corrigido:** os testes que só valem no Windows pulam no Mac, e a suíte do Mac termina sem falhas.
- Contribuição de Mario Costa, que relatou tudo isso, com o conserto do ffmpeg já medido, ao instalar o app num Mac.

## 2026-12-09 — contribuir sem conta no GitHub

- **Adicionado:** a **caixa de entrada do kit**. Quem não tem (ou não quer usar) uma conta no GitHub contribui do mesmo
  jeito: o seu Claude prepara o relato com a skill `ciclo-contribuir`, passa a varredura, mostra o que vai sair e, com o seu
  "pode enviar", manda pela `ferramentas/enviar_sem_github.py`. Vai só texto e código; da tela, no máximo o print de uma
  janela de erro, recortado nela (ou a descrição do que a janela diz). O envio não leva o seu nome nem a sua conta: o
  crédito é o que você escrever no relato. Você acompanha pelo código que o envio devolve (`--acompanhar <id>`).

## 2026-12-01 — o Media Composer 2021 por dentro, sem a API dos mais novos

- **Adicionado:** o app trabalha com o **Media Composer 2021 no Windows**, que não tem a API dos MCs de 2023 em diante. Uma
  biblioteca do app conversa com o MC por dentro, pelo servidor interno de automação que a própria Avid usa nos testes
  dela — sem instalar nada como administrador e sem mexer na licença. Funciona no build medido (21.12.10); em outro, o app
  recusa em vez de arriscar. Com ela, o assistente:
  - lê a **seleção da timeline** (inclusive segmento com efeito, efeitos empilhados e Collapse);
  - executa **comandos do MC pelo número**, com o MC atrás de outras janelas;
  - **importa AAF** numa bin (e recusa se a bin não puder receber, em vez de importar na errada);
  - **move itens entre bins** (e recusa o que duplicaria);
  - **exporta AAF** de uma sequência.
- **Adicionado:** o **Conformar no MC 2021**. "Carregar a seleção da timeline" confere a sequência e cada master contra as
  bins do projeto, e o **relink** roda inteiro: os originais são linkados pelo Source Browser, dirigido por dentro (o
  mouse e o teclado não são usados, e cada arquivo é conferido antes e depois do Link). No laboratório: 4 de 4 masters
  online em 18,6 s, com a timeline no Record mostrando o original.
- **Mudado:** **fechar o Media Composer**. A pergunta "Leave the application?" aparece sempre, e agora o app responde a
  ela sem olhar a tela: 1,4 s depois de pedir para sair, e o MC fecha em ~10 s.
- **Adicionado no banco:** `plugins/avid-panel-sdk/aro-windows.md` — o mapa do canal por dentro do MC 2021 (como ligá-lo,
  as 655 funções, o que cada operação do relink usa, e as armadilhas medidas: o diálogo que trava o canal, o item linkado
  que aparece antes de ganhar o nome, a bin que só se fecha pelo contêiner certo).

## 2026-11-30 — o Windows de ponta a ponta, e os avisos que não param mais o trabalho

- **Corrigido:** levar uma timeline da Carta para o Media Composer no Windows deixava 30 mídias offline com o arquivo
  no disco. Eram três causas, todas consertadas: o nome da pasta de trabalho tinha um caractere que o MC do Windows lê
  errado; a mídia do próprio Avid com DUAS cópias no disco era pedida pela cópia que o MC não usa; e o índice de mídia
  atrasado escondia arquivos (com acento no nome) que o MC aceita. Agora o corte de um curta (866 planos) chega com
  0 offline — pelo botão e pelo arrasto.
- **Adicionado:** o app responde sozinho às janelas que o Media Composer abre no caminho — a do trial, a da licença,
  a do teclado, a de volume não montado, a de bin na lixeira e a da taxa do áudio ("Audio Start-Time Options": a taxa
  do projeto + OK to All) —, desde que o programa abre e durante as operações longas. A janela que ele não conhece
  vira uma foto e um aviso na hora ("responda na tela dele"), em vez de o trabalho parar calado até um prazo estourar.
- **Adicionado:** o mesmo para o Premiere: o render e a abertura de projeto aparecem como andamento (com a porcentagem
  que o próprio Premiere mostra), e as perguntas (salvar ao fechar, apagar os renders) nunca são respondidas pelo app —
  ele avisa você.
- **Adicionado:** as fotos dessas janelas vão junto com o app. O `AGENTS.md` ensina o seu Claude a reconhecer cada
  uma, a ensinar à vigia uma janela que ela ainda não conhece e a devolver essa janela ao kit, sem nome de projeto ou de
  pessoa na foto. Cada janela catalogada poupa a próxima pessoa de travar no mesmo lugar.
- **Adicionado:** o cursor do Ciclo Assist. Quando o app age na tela, uma seta verde-água com o nome dele mostra onde
  — andando com movimento suave, entrando e saindo com animação —, sem tomar o seu mouse. O contorno verde-água de
  "piloto em ação" também entra e sai com animação.
- **Mudado:** as janelas do Premiere voltam ao painel Project no fim da importação, sem mouse e com o Premiere atrás.
- **Adicionado no banco:** a sequência de janelas da abertura do MC no Windows; o MC 24.6 lendo nomes com acento
  errado também no caminho da BIN; o "segundo mouse" de programas de acesso remoto é desenho + entrada no mesmo cursor
  (o Windows tem um cursor só); os diálogos do Premiere vistos de fora (o progresso no título).
- **Problema conhecido (máquina):** num notebook com placa de vídeo modesta, a análise automática de IA do Premiere
  2027 (vem LIGADA numa instalação nova) derrubou o Windows com tela azul. Desligue em Preferences › Media Analysis &
  Transcription antes de importar.
- **Corrigido:** o laboratório gerava mídia diferente conforme a versão do ffmpeg: com o 7.1 (comum no Windows), o MP4
  saía sem timecode e o MXF em 29,97 drop-frame não era gerado, e o diagnóstico B01 falhava. O gerador agora declara a
  taxa exata na saída (30000/1001, e não "29.97"), e o 7.1 e o 8.1 geram o mesmo arquivo.
- **Adicionado no banco**, contribuição de [@marcelodaros](https://github.com/marcelodaros): o pan do clipe no
  Media Composer (o centro é 16384, e o clipe sem pan gravado segue o pan padrão de quem abre a timeline — para mandar
  ao músico, grave o pan) e, no Resolve 21.1/21.2 pela API, a legenda SRT que cai no fim da timeline (e como pô-la no
  lugar), o negrito perdido no itálico, a legenda queimada, o "Restrict to" do H.264 e a trilha de áudio do render que
  a API não escolhe. Os relatos inteiros estão em `contribuicoes/` (ainda sem reprodução no laboratório).
- **Mudado:** o crédito nas "Últimas atualizações" agora é um só para todo mundo — "contribuição de @…" —, inclusive
  para quem mantém o kit. O kit é de quem contribui.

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

Contribuição de [@marcelodaros](https://github.com/marcelodaros) (Marcelo Daros): os relatos de 24 e 25/11 —
o diagnóstico num Mac Intel, o Resolve Studio 21.2 e o ffprobe 9.0.2 — trouxeram as correções abaixo.


- **Corrigido:** a bancada do Media Composer roda no Mac (a API: preset, export, import, montar sequência). O cliente da
  API vem do app aberto (`ciclo-assist-kit-nle`, clonado dentro do kit); abrir o programa e criar projeto pelo piloto
  segue só no Windows, e a bancada diz isso em vez de quebrar. (Achado por @marcelodaros, num Mac Intel.)
- **Corrigido:** um teste do laboratório lia o ffprobe em CSV e falhava com o ffprobe 9.0.2, que repete a linha do
  stream; agora lê em JSON. (Achado por @marcelodaros.)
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
