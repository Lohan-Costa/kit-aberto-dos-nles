# Avid: sequência com grupo (multicam) montada por AAF só troca de câmera se o grupo entrar como Selector

- Programa e versão: Avid Media Composer 24.12.6 (gRPC local na porta 9100) · pyaaf2 · pyavb · DaVinci Resolve Studio 21.1.2 (ingest)
- Sistema: macOS 26 (Intel), monitor 2560×1440
- Confiança: **confirmado** nesta máquina, numa diária real com 4 grupos de 2 câmeras + gravador. Não foi reproduzido
  com mídia sintética do laboratório (ver "O que não se mediu").
- Como reproduzir: os passos abaixo; `seletor_aaf.py` nesta pasta.

## O que se viu

Uma sequência montada por AAF (composition-only, referências resolvidas por MobID com as bins abertas) com cada trecho
multicam como `SourceClip` apontando para o mob do grupo:
- importa sem erro, fica online e toca a câmera selecionada;
- mas o Avid trata o trecho como clipe comum. Com o MultiCamera Mode ligado, o Source mostra um ângulo só. O
  `Next in Group` (comando 6101) não muda nada.

Os grupos em si estavam certos: feitos pelo Avid, tanto pelo MultiGroup quanto pelo Group Clips.

## O que se mediu

Para comparar, o grupo foi editado pelo próprio Avid (Overwrite) numa cópia da sequência, e as duas versões foram lidas
com o pyavb:

| | a edição nativa grava | o AAF tinha gravado |
|---|---|---|
| vídeo | `Selector` (selected = índice) com N alternativas | `SourceClip` → mob do grupo |
| som | `Selector` de 1 | `SourceClip` → mob do grupo |

- As alternativas do `Selector` são `SourceClip`s para o mob interno do grupo (`CompositionMob`, usage que o pyavb
  mostra como `groupoofter`, não `user_placed`).
- Esse mob interno tem as trilhas V1, A1–A8, V2… A V1 e a V2 são uma sequência por câmera, com filler em volta.
- Escrever o `Selector` no AAF pelo pyaaf2 (`Selected` + `Alternates`) dá, depois de importado, a MESMA estrutura da
  edição nativa.
- Nessa sequência, o `Next in Group` troca a câmera: o `selected` passa de 0 para 1, e o nome na timeline muda para a
  outra câmera.
- O MultiCamera Mode mostra os ângulos, com o ativo marcado em verde.
- O SlotID no AAF para o mob interno segue a ordem das trilhas: V1=1, A1–A8=2–9, V2=10. Isso foi conferido em 2 ângulos.
- Uma diária inteira (1.544 pedaços, 36 seletores) foi refeita assim. A comparação pedaço a pedaço com a versão antiga
  bateu: posição, duração e origem iguais, 0 diferenças.

Achados menores da mesma sessão, todos `confirmado` em 1 caso, MC 24.12.6 Mac:
- **Comandos com diálogo:** `DoCommand(1819)` (MultiGroup) responde "Completed" sem abrir o diálogo. Pelo menu Clip ›
  MultiGroup... ele abre. Com o Group Clips (1816) aconteceu o mesmo.
- **Alerta bloqueia a API:** um alerta modal do Avid (ex.: AutoSync "Exception: AUTO_TC_TROUBLE") trava a API gRPC,
  e as chamadas dão `DEADLINE_EXCEEDED` até alguém fechar o alerta.
- **Master só de vídeo:** sai de um AAF com o master de `link_external_mxf` sem os slots de som e com MobID novo. Usa as
  mesmas MXF OP-Atom.
- **Câmera de bolso (DJI Osmo Pocket 3):** o TC é o relógio no início do clipe. Ele deriva de forma irregular contra o
  TC jamado (≈0,4–1,9 s/h na mesma diária) e não deriva dentro do clipe. Interpolar entre pontos medidos por forma de
  onda deu mediana de 0,03 s (leave-one-out). O ajuste linear chegou a 0,95 s de erro.
- **Gravador (MixPre-10 II):** com pre-roll, um take pode se sobrepor ao anterior com o mesmo áudio (correlação 1,00).
  Na timeline, cortar a cabeça do take seguinte resolve.
- **Menu do botão direito:** no Record monitor, o menu não lista as câmeras de um grupo, nem na edição nativa. A troca
  funcionou pelo MultiCamera Mode (clique no ângulo) e pelos comandos Next/Previous in Group e MultiCam 1–9.

## O que não se mediu

- Não foi reproduzido com mídia sintética. A receita seria: 2 câmeras sintéticas com TC sobreposto e 1 WAV
  polifônico → Group Clips → AAF com `SourceClip` e AAF com `Selector` → importar os dois → `Next in Group` em cada um.
- Grupos com mais de 2 ângulos (SlotIDs V3+), MultiGroup com vários subgrupos e Windows.
- Se outras versões do MC aceitam o `SourceClip` para o grupo como grupo.
- Se o menu do botão direito lista as câmeras em alguma configuração (preferência, modo, seleção de trilha).
