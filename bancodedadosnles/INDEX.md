# INDEX — o mapa do banco (gerado por `gerar_indice.py`; não edite à mão)

**Quem lê este banco é a IA** (decisão do autor, 2026-12-06): o humano acompanha pelo site do kit. Por isso este índice é
um MAPA — uma linha por arquivo, o título dele — e o conhecimento mora no arquivo do assunto. Ache o tema aqui ou com
`grep -ril "<termo>" bancodedadosnles` e abra o arquivo. Cada pasta tem um `fontes.md` (de onde veio cada fato).
O índice antigo, de parágrafos, ficou em [historico/INDEX-ate-2026-12-06.md](historico/INDEX-ate-2026-12-06.md): se um
assunto parecer faltar, procure lá e TRAGA para o arquivo do assunto.

Regras: [README.md](README.md) (o que é o banco) · [CONVENCOES.md](CONVENCOES.md) (confiança, versão, JSON, como registrar).

## As regras master (leia antes de qualquer tarefa)

- ⭐⭐⭐ [Matriz de plataforma Windows ⇄ macOS](transversal/matriz-de-plataforma.md) · [.json](transversal/matriz-de-plataforma.json) · [verificar_plataforma.py](verificar_plataforma.py) — antes de tocar em caminho, disco, PATH, processo, porta, encoding ou diálogo do sistema.
- ⭐⭐⭐ [O app único, fora do NLE](transversal/app-unico-fora-do-nle.md) — o desenho da família: uma janela, os NLEs servidos por fora.
- ⭐⭐ [Operações conhecidas](transversal/operacoes.md) — o que o banco já sabe por OPERAÇÃO (o gancho `ganchos/operacoes_conhecidas.py` injeta antes da chamada).
- ⭐⭐ [Operações de NLE](transversal/operacoes-de-nle.md) — o mapa por MECÂNICA.
- ⭐⭐ [Bugs do mundo real](transversal/bugs-do-mundo-real.md) · [.json](transversal/bugs-do-mundo-real.json) — bug de produção vira regra geral com o estado por app × NLE.
- ⭐ [Ferramentas de desenvolvimento](transversal/ferramentas-de-desenvolvimento.md) — REA, piloto, zelador, laboratório, skills.
- ⭐ [Onde a verdade foi descoberta (app → protocolo)](transversal/mapa-app-protocolo.md) — os apps da família citados pelo nome da pasta (onde moram: `../CATALOGO.md`).


## Protocolos — formatos de arquivo


### [AAF — Avid Advanced Authoring Format](protocolos/aaf/) · maturidade: **alta**
- dados (para os apps): [ama-constantes.json](protocolos/aaf/dados/ama-constantes.json) · [appcodes.json](protocolos/aaf/dados/appcodes.json) · [descriptors.json](protocolos/aaf/dados/descriptors.json) · [operationdefs.json](protocolos/aaf/dados/operationdefs.json)
- [protocolos/aaf/README.md](protocolos/aaf/README.md) — AAF — Avid Advanced Authoring Format
- [protocolos/aaf/efeitos.md](protocolos/aaf/efeitos.md) — AAF — Efeitos
- [protocolos/aaf/escrita.md](protocolos/aaf/escrita.md) — AAF — Escrita (relink e AMA)
- [protocolos/aaf/estruturas.md](protocolos/aaf/estruturas.md) — AAF — Estruturas
- [protocolos/aaf/geracao.md](protocolos/aaf/geracao.md) — AAF — Geração de timeline do zero (que abre no MC 2021)

### [AVB — Avid Bin (formato AObjDoc)](protocolos/avb/) · maturidade: **alta**
- dados (para os apps): [ama-online.json](protocolos/avb/dados/ama-online.json) · [autorar-comp-only.json](protocolos/avb/dados/autorar-comp-only.json) · [autorar-subclipe.json](protocolos/avb/dados/autorar-subclipe.json) · [avb-classes.json](protocolos/avb/dados/avb-classes.json) · [avb-header.json](protocolos/avb/dados/avb-header.json) · [bin-metadata.json](protocolos/avb/dados/bin-metadata.json) · [cdci-video-descriptor.json](protocolos/avb/dados/cdci-video-descriptor.json) · [codec-templates.csv](protocolos/avb/dados/codec-templates.csv) · [codec-templates.json](protocolos/avb/dados/codec-templates.json) · [efeitos-eff2-mc25.txt](protocolos/avb/dados/efeitos-eff2-mc25.txt) · [efeitos-na-bin.json](protocolos/avb/dados/efeitos-na-bin.json) · [efeitos-paleta-mc25.json](protocolos/avb/dados/efeitos-paleta-mc25.json) · [entrelacamento-e-locators.json](protocolos/avb/dados/entrelacamento-e-locators.json) · [ler-timeline-sem-aaf.json](protocolos/avb/dados/ler-timeline-sem-aaf.json) · [nomes-gerados-pelo-mc.json](protocolos/avb/dados/nomes-gerados-pelo-mc.json) · [pcma-audio-descriptor.json](protocolos/avb/dados/pcma-audio-descriptor.json) · [titler-plus-mqp.json](protocolos/avb/dados/titler-plus-mqp.json) · [titler-texto.json](protocolos/avb/dados/titler-texto.json) · [track-session-attrs.json](protocolos/avb/dados/track-session-attrs.json) · [transicoes-handle.json](protocolos/avb/dados/transicoes-handle.json)
- [protocolos/avb/README.md](protocolos/avb/README.md) — AVB — Avid Bin (formato AObjDoc)
- [protocolos/avb/color-correction.md](protocolos/avb/color-correction.md) — Color Correction do Media Composer: como a bin guarda e o que cada controle faz ao pixel
- [protocolos/avb/escrita.md](protocolos/avb/escrita.md) — .avb — escrita / relink
- [protocolos/avb/estruturas.md](protocolos/avb/estruturas.md) — .avb — modelo de objetos e estruturas
- [protocolos/avb/formato-binario.md](protocolos/avb/formato-binario.md) — .avb — formato binário (AObjDoc)
- [protocolos/avb/plugins-e-handlers.md](protocolos/avb/plugins-e-handlers.md) — Quem lê a mídia: plugins AMA, motores e a identidade gravada na bin
- [protocolos/avb/sincronizacao-e-subclipes.md](protocolos/avb/sincronizacao-e-subclipes.md) — A bin sincronizada e a autoria de subclipe

### [DRT / DRP — DaVinci Resolve Timeline / Project](protocolos/drt-drp/) · maturidade: **média**
- dados (para os apps): [clip-formato.json](protocolos/drt-drp/dados/clip-formato.json) · [effectfiltersba.json](protocolos/drt-drp/dados/effectfiltersba.json) · [marcadores-e-cores.json](protocolos/drt-drp/dados/marcadores-e-cores.json) · [text-gerador.json](protocolos/drt-drp/dados/text-gerador.json) · [timemap.json](protocolos/drt-drp/dados/timemap.json)
- [protocolos/drt-drp/README.md](protocolos/drt-drp/README.md) — DRT / DRP — DaVinci Resolve Timeline / Project
- [protocolos/drt-drp/estruturas.md](protocolos/drt-drp/estruturas.md) — DRT/DRP — Estruturas
- [protocolos/drt-drp/magic-mask.md](protocolos/drt-drp/magic-mask.md) — Magic Mask do Fusion no DRT/DRP — o tracking NÃO viaja

### [EDL (CMX 3600 e as variantes File_32/File_129) — o que o Premiere e o Media Composer escrevem](protocolos/edl/) · maturidade: **inicial (1 sequência medida)**
- [protocolos/edl/README.md](protocolos/edl/README.md) — EDL (CMX 3600 e as variantes File_32/File_129) — o que o Premiere e o Media Composer escrevem

### [FLE — a EDL da FilmLight (Baselight, Daylight)](protocolos/fle/) · maturidade: **baixa (spec lida, nada medido)**
- [protocolos/fle/README.md](protocolos/fle/README.md) — FLE — a EDL da FilmLight (Baselight, Daylight)

### [MSM — bancos de mídia do Avid (.mdb, .pmr) e AMA Management](protocolos/msm/) · maturidade: **média-alta (leitura do `.mdb` confirmada)**
- dados (para os apps): [bento-label.json](protocolos/msm/dados/bento-label.json) · [bento-toc.json](protocolos/msm/dados/bento-toc.json) · [mdb-clip-fields.json](protocolos/msm/dados/mdb-clip-fields.json) · [pmr-record.json](protocolos/msm/dados/pmr-record.json)
- [protocolos/msm/README.md](protocolos/msm/README.md) — MSM — bancos de mídia do Avid (.mdb, .pmr) e AMA Management
- [protocolos/msm/ama-management.md](protocolos/msm/ama-management.md) — AMA Management — XML + AMA Metadata Folders
- [protocolos/msm/mdb-bento.md](protocolos/msm/mdb-bento.md) — msmMMOB.mdb — container Bento/OMFI
- [protocolos/msm/pmr-fmid.md](protocolos/msm/pmr-fmid.md) — msmFMID.pmr / amaFMID.pmr — índice File Media ID

### [MXF — essência / wrapper (e identidade UMID)](protocolos/mxf/) · maturidade: **média (parcial)**
- dados (para os apps): [opatom-grouping.json](protocolos/mxf/dados/opatom-grouping.json) · [opatom-timecode.json](protocolos/mxf/dados/opatom-timecode.json) · [xocn-sony.json](protocolos/mxf/dados/xocn-sony.json)
- [protocolos/mxf/README.md](protocolos/mxf/README.md) — MXF — essência / wrapper (e identidade UMID)
- [protocolos/mxf/codecs-proprietarios.md](protocolos/mxf/codecs-proprietarios.md) — MXF com codec proprietário — identificar antes de tentar ler
- [protocolos/mxf/timecode.md](protocolos/mxf/timecode.md) — MXF — de onde tirar o TIMECODE (e as três formas de tirar errado)

### [OTIO — OpenTimelineIO (intercâmbio aberto)](protocolos/otio/) · maturidade: **baixa (stub)**
- [protocolos/otio/README.md](protocolos/otio/README.md) — OTIO — OpenTimelineIO (intercâmbio aberto)

### [PRMF — a máscara de OBJETO do Premiere 2026 (rotoscopia automática)](protocolos/prmf/) · maturidade: **leitura confirmada**
- [protocolos/prmf/README.md](protocolos/prmf/README.md) — PRMF — a máscara de OBJETO do Premiere 2026 (rotoscopia automática)

### [Projeto Avid — o `.avp`, o projeto em rede e o binlock (`.lck`)](protocolos/projeto-avid/) · maturidade: **média (formato confirmado; semântica do lock por relato)**
- dados (para os apps): [avp-formato.json](protocolos/projeto-avid/dados/avp-formato.json) · [binlock.json](protocolos/projeto-avid/dados/binlock.json)
- [protocolos/projeto-avid/README.md](protocolos/projeto-avid/README.md) — Projeto Avid — o `.avp`, o projeto em rede e o binlock (`.lck`)
- [protocolos/projeto-avid/storage-como-integracao.md](protocolos/projeto-avid/storage-como-integracao.md) — Bin locking de verdade — e o terceiro eixo de integração: ficar EMBAIXO do app

### [PRPROJ — Adobe Premiere Pro Project](protocolos/prproj/) · maturidade: **alta (escrita confirmada)**
- dados (para os apps): [classids.json](protocolos/prproj/dados/classids.json) · [geometria.json](protocolos/prproj/dados/geometria.json) · [regras-escrita.json](protocolos/prproj/dados/regras-escrita.json) · [ticks.json](protocolos/prproj/dados/ticks.json) · [type-guids.json](protocolos/prproj/dados/type-guids.json)
- [protocolos/prproj/README.md](protocolos/prproj/README.md) — PRPROJ — Adobe Premiere Pro Project
- [protocolos/prproj/audio-adaptativo.md](protocolos/prproj/audio-adaptativo.md) — PRPROJ — Áudio com canais adaptativos (crítico)
- [protocolos/prproj/escrita.md](protocolos/prproj/escrita.md) — PRPROJ — Escrita: as regras que o Premiere não perdoa
- [protocolos/prproj/estruturas.md](protocolos/prproj/estruturas.md) — PRPROJ — Estruturas
- [protocolos/prproj/projeto-multicam.md](protocolos/prproj/projeto-multicam.md) — PRPROJ — Layout do projeto multicam completo
- [protocolos/prproj/relink-e-geometria.md](protocolos/prproj/relink-e-geometria.md) — PRPROJ — Relink e geometria: trocar a mídia de baixo de um corte pronto
- [protocolos/prproj/titulo-essential-graphics.md](protocolos/prproj/titulo-essential-graphics.md) — O título do Essential Graphics (Basic Title) — o mapa do `Source Text`, controle a controle

## Plugins e APIs dos NLEs


### [Plugins — Avid Media Composer (Panel SDK)](plugins/avid-panel-sdk/) · maturidade: **alta (API em uso numa integração de produção)**
- dados (para os apps): [arrastar.json](plugins/avid-panel-sdk/dados/arrastar.json) · [docommand-commands.json](plugins/avid-panel-sdk/dados/docommand-commands.json) · [export-presets.json](plugins/avid-panel-sdk/dados/export-presets.json) · [manifest-schema.json](plugins/avid-panel-sdk/dados/manifest-schema.json) · [mcapi-grpc.json](plugins/avid-panel-sdk/dados/mcapi-grpc.json) · [mcapi.json](plugins/avid-panel-sdk/dados/mcapi.json) · [mcapi.proto](plugins/avid-panel-sdk/dados/mcapi.proto) · [presets](plugins/avid-panel-sdk/dados/presets) · [runtime.json](plugins/avid-panel-sdk/dados/runtime.json) · [windows.json](plugins/avid-panel-sdk/dados/windows.json)
- [plugins/avid-panel-sdk/README.md](plugins/avid-panel-sdk/README.md) — Plugins — Avid Media Composer (Panel SDK)
- [plugins/avid-panel-sdk/aro-windows.md](plugins/avid-panel-sdk/aro-windows.md) — O ARO no Windows — dirigir o Media Composer 2021 por dentro, sem gRPC, sem painel e sem administrador
- [plugins/avid-panel-sdk/arquitetura.md](plugins/avid-panel-sdk/arquitetura.md) — Panel SDK do Media Composer — estrutura e como foi descoberto
- [plugins/avid-panel-sdk/arrastar.md](plugins/avid-panel-sdk/arrastar.md) — Arrastar do Media Composer para dentro de um painel
- [plugins/avid-panel-sdk/ativar-no-2021-ftf.md](plugins/avid-panel-sdk/ativar-no-2021-ftf.md) — Ligar o Panel SDK no MC 2021.12 — o toggle `3PDevPanelSDK` e o Feature Toggle File (FTF)
- [plugins/avid-panel-sdk/copia-da-timeline.md](plugins/avid-panel-sdk/copia-da-timeline.md) — A cópia do editor (Ctrl+C na timeline) — como um painel lê exatamente o que foi selecionado
- [plugins/avid-panel-sdk/esion-arquitetura.md](plugins/avid-panel-sdk/esion-arquitetura.md) — ESION Studio (Acclaim Audio) — o 5º produto dissecado, e o 2º painel do Avid
- [plugins/avid-panel-sdk/paineis-de-terceiros.md](plugins/avid-panel-sdk/paineis-de-terceiros.md) — Painéis de terceiros — o que dois parceiros oficiais fazem
- [plugins/avid-panel-sdk/quickture-avid-helper.md](plugins/avid-panel-sdk/quickture-avid-helper.md) — Quickture Avid Helper — o 3º painel do Avid, e a validação que ele NÃO trouxe
- [plugins/avid-panel-sdk/roadmap.md](plugins/avid-panel-sdk/roadmap.md) — Roadmap — o que construir sobre o Panel SDK / mcapi do Media Composer
- [plugins/avid-panel-sdk/windows.md](plugins/avid-panel-sdk/windows.md) — Panel SDK no WINDOWS — e o que muda de VERSÃO para VERSÃO
- [plugins/avid-panel-sdk/dados/docommand-comandos.md](plugins/avid-panel-sdk/dados/docommand-comandos.md) — DoCommand — catálogo completo de comandos do Media Composer

### [Baselight (FilmLight) — projetos, mídia, conform e a FLAPI](plugins/baselight/) · maturidade: **baixa (doc oficial lida, nada medido)**
- [plugins/baselight/README.md](plugins/baselight/README.md) — Baselight (FilmLight) — projetos, mídia, conform e a FLAPI

### [Final Cut Pro — como se fala com ele por fora](plugins/final-cut/)
- [plugins/final-cut/README.md](plugins/final-cut/README.md) — Final Cut Pro — como se fala com ele por fora

### [Plugins — Premiere Pro (CEP)](plugins/premiere-cep/) · maturidade: **alta (painel validado)**
- dados (para os apps): [api-metodos.json](plugins/premiere-cep/dados/api-metodos.json) · [avisos-de-abertura](plugins/premiere-cep/dados/avisos-de-abertura) · [chat-video-pro.json](plugins/premiere-cep/dados/chat-video-pro.json) · [chopchop.json](plugins/premiere-cep/dados/chopchop.json) · [distribuicao.json](plugins/premiere-cep/dados/distribuicao.json) · [eddie-ai.json](plugins/premiere-cep/dados/eddie-ai.json) · [premiere-copilot.json](plugins/premiere-cep/dados/premiere-copilot.json) · [quatro-paineis.json](plugins/premiere-cep/dados/quatro-paineis.json) · [selector.json](plugins/premiere-cep/dados/selector.json)
- [plugins/premiere-cep/README.md](plugins/premiere-cep/README.md) — Plugins — Premiere Pro (CEP)
- [plugins/premiere-cep/addendum-desofuscacao.md](plugins/premiere-cep/addendum-desofuscacao.md) — Addendum — o que a desofuscação revelou (e o que ela corrigiu)
- [plugins/premiere-cep/api-extendscript.md](plugins/premiere-cep/api-extendscript.md) — ExtendScript do Premiere — API de montagem de timeline (e as armadilhas)
- [plugins/premiere-cep/arrastar-e-selecao.md](plugins/premiere-cep/arrastar-e-selecao.md) — Arrastar para um painel CEP, e o que uma seleção de bin devolve
- [plugins/premiere-cep/avisos-de-abertura.md](plugins/premiere-cep/avisos-de-abertura.md) — Premiere: os avisos que sobem ao ABRIR depois de uma queda — e como saber ANTES
- [plugins/premiere-cep/chat-video-pro-arquitetura.md](plugins/premiere-cep/chat-video-pro-arquitetura.md) — Chat Video Pro — painel que carrega o próprio Node, ffmpeg e um índice RAG
- [plugins/premiere-cep/chopchop-algoritmo.md](plugins/premiere-cep/chopchop-algoritmo.md) — Chop Chop (Resolve) — a leitura completa do algoritmo
- [plugins/premiere-cep/chopchop-arquitetura.md](plugins/premiere-cep/chopchop-arquitetura.md) — Chop Chop Sync and Bin — o concorrente direto, nos dois NLEs
- [plugins/premiere-cep/distribuicao-e-licenciamento.md](plugins/premiere-cep/distribuicao-e-licenciamento.md) — Distribuir e licenciar um painel CEP
- [plugins/premiere-cep/eddie-ai-arquitetura.md](plugins/premiere-cep/eddie-ai-arquitetura.md) — Eddie AI — como um assistente de decupagem dirige o Premiere
- [plugins/premiere-cep/painel-servido-e-identidade.md](plugins/premiere-cep/painel-servido-e-identidade.md) — Painel servido por HTTP, extensão invisível, e o que o Premiere diz da identidade de um item
- [plugins/premiere-cep/premiere-copilot-arquitetura.md](plugins/premiere-cep/premiere-copilot-arquitetura.md) — Premiere Copilot — painel que baixa o próprio aplicativo a cada abertura
- [plugins/premiere-cep/quatro-paineis-timeline.md](plugins/premiere-cep/quatro-paineis-timeline.md) — Quatro painéis do Premiere — o catálogo de operações, e o que dizem sobre o redesenho
- [plugins/premiere-cep/quickture-ppro.md](plugins/premiere-cep/quickture-ppro.md) — Quickture (Premiere) — a maior superfície de ExtendScript que este banco leu
- [plugins/premiere-cep/selector-conform.md](plugins/premiere-cep/selector-conform.md) — Selector for Premiere Pro — o vocabulário de seleção, e o filtro que eles NÃO conseguiram entregar
- [plugins/premiere-cep/subclipe-e-merged-clip.md](plugins/premiere-cep/subclipe-e-merged-clip.md) — Subclipe e Merged Clip no Premiere — o que já está respondido, e o que falta medir

### [DaVinci Resolve — API de scripting (Python / Lua)](plugins/resolve-scripting/) · maturidade: **média-alta (montagem validada em produção)**
- dados (para os apps): [api-metodos.json](plugins/resolve-scripting/dados/api-metodos.json)
- [plugins/resolve-scripting/README.md](plugins/resolve-scripting/README.md) — DaVinci Resolve — API de scripting (Python / Lua)
- [plugins/resolve-scripting/api-scripting.md](plugins/resolve-scripting/api-scripting.md) — API de scripting do Resolve — operações e armadilhas
- [plugins/resolve-scripting/workflow-integration.md](plugins/resolve-scripting/workflow-integration.md) — Workflow Integration Plugins — a OUTRA superfície do Resolve

## Transversal — o que não pertence a um formato só

- [transversal/README.md](transversal/README.md) — Transversal — o que não pertence a um formato só
- [transversal/ambiente-media-composer-windows.md](transversal/ambiente-media-composer-windows.md) · [.json](transversal/ambiente-media-composer-windows.json) — Ambiente do Media Composer no Windows — o que quebra fora do formato
- [transversal/analise-de-executaveis.md](transversal/analise-de-executaveis.md) · [.json](transversal/analise-de-executaveis.json) — Analisar o executável do concorrente
- [transversal/app-unico-fora-do-nle.md](transversal/app-unico-fora-do-nle.md) — O app único, fora do NLE — o desenho da família, e por que voltamos a ele
- [transversal/assinatura-de-origem.md](transversal/assinatura-de-origem.md) · [.json](transversal/assinatura-de-origem.json) — Assinatura de origem de AAF, xmeml, FCPXML e OTIO — quem escreveu este arquivo?
- [transversal/banco-de-midias-compartilhado.md](transversal/banco-de-midias-compartilhado.md) · [.json](transversal/banco-de-midias-compartilhado.json) — Banco de mídias compartilhado — cache de casamento entre apps e entre pessoas
- [transversal/bugs-do-mundo-real.md](transversal/bugs-do-mundo-real.md) · [.json](transversal/bugs-do-mundo-real.json) — Bugs do mundo real — o que um app errou e todos os outros têm de conferir
- [transversal/busca-visual-no-acervo.md](transversal/busca-visual-no-acervo.md) — Busca visual no acervo — "onde mais eu tenho um plano assim?"
- [transversal/caminhos-e-storage-producao.md](transversal/caminhos-e-storage-producao.md) · [.json](transversal/caminhos-e-storage-producao.json) — Caminhos e storage em produção — como o original é referenciado e onde ele mora
- [transversal/cli-do-modelo-como-motor.md](transversal/cli-do-modelo-como-motor.md) · [.json](transversal/cli-do-modelo-como-motor.json) — O CLI do modelo como MOTOR do plugin — contrato, limites e o que custa
- [transversal/decupagem-por-transcricao.md](transversal/decupagem-por-transcricao.md) — Decupagem por transcrição — o roteiro escrito **não é** a verdade
- [transversal/desenvolvimento-cross-platform.md](transversal/desenvolvimento-cross-platform.md) · [.json](transversal/desenvolvimento-cross-platform.json) — Desenvolver o MESMO projeto em macOS e Windows — armadilhas medidas
- [transversal/deteccao-de-corte.md](transversal/deteccao-de-corte.md) — Detecção de corte, dissolve e fade — onde um plano começa e termina
- [transversal/entrega-para-cor.md](transversal/entrega-para-cor.md) — Entrega para a COR — o que uma casa de finalização pede (o conform visto do outro lado)
- [transversal/ferramentas-de-desenvolvimento.md](transversal/ferramentas-de-desenvolvimento.md) — As ferramentas de desenvolvimento da família
- [transversal/ffmpeg-no-navegador.md](transversal/ffmpeg-no-navegador.md) — ffmpeg dentro do navegador (ffmpeg.wasm) — o que trava e o que funciona
- [transversal/ia-embarcada-nos-nles.md](transversal/ia-embarcada-nos-nles.md) — A IA que o Premiere e o Resolve embarcam — e o que isso ensina a quem constrói plugin
- [transversal/libras-no-dcp.md](transversal/libras-no-dcp.md) — Libras no DCP — vídeo VP9 empacotado como áudio PCM (ISDCF Doc 13)
- [transversal/mapa-app-protocolo.md](transversal/mapa-app-protocolo.md) — Onde a verdade foi descoberta — mapa app → protocolo
- [transversal/mapa-de-portas.md](transversal/mapa-de-portas.md) — Mapa de portas da família — quem escuta onde, e o que colide
- [transversal/matriz-de-plataforma.md](transversal/matriz-de-plataforma.md) · [.json](transversal/matriz-de-plataforma.json) — Matriz de plataforma — Windows ⇄ macOS, variável por variável
- [transversal/medir-sync-contra-gabarito.md](transversal/medir-sync-contra-gabarito.md) — Medir sync contra gabarito — a bin do editor como instrumento
- [transversal/metadado-de-canal-do-som-direto.md](transversal/metadado-de-canal-do-som-direto.md) · [.json](transversal/metadado-de-canal-do-som-direto.json) — Metadado de canal do som direto — onde vive, e as quatro condições em que ele chega
- [transversal/modelo-de-execucao-de-agente.md](transversal/modelo-de-execucao-de-agente.md) · [.json](transversal/modelo-de-execucao-de-agente.json) — Modelo de execução: como a decisão de um agente chega na timeline
- [transversal/modelo-neutro-efeitos.md](transversal/modelo-neutro-efeitos.md) · [.json](transversal/modelo-neutro-efeitos.json) — Modelo neutro de efeitos — a "pedra de Roseta" entre NLEs
- [transversal/nomes-por-padrao-wildcard.md](transversal/nomes-por-padrao-wildcard.md) — Nomes por padrão: a gramática de wildcard, e as armadilhas dela
- [transversal/olho-continuo-sem-token.md](transversal/olho-continuo-sem-token.md) — O olho contínuo do piloto: captura, mudança e OCR do sistema, sem token
- [transversal/operacoes-de-nle.md](transversal/operacoes-de-nle.md) — Operações de NLE — o mapa por MECÂNICA, não por produto
- [transversal/operacoes.md](transversal/operacoes.md) — Operações conhecidas: o que o banco já sabe ANTES de você chamar
- [transversal/orquestracao-fora-do-nle.md](transversal/orquestracao-fora-do-nle.md) — Orquestrar fluxos FORA do NLE: Griptape, MCP nos dois sentidos, central com avisos e porteiro
- [transversal/post-producer-arquitetura.md](transversal/post-producer-arquitetura.md) — Post Producer (post.mov): arquitetura
- [transversal/publicar-repo-privado-e-sanitizar.md](transversal/publicar-repo-privado-e-sanitizar.md) · [.json](transversal/publicar-repo-privado-e-sanitizar.json) — Publicar um repositório privado como público — o fluxo, e o que vaza nele
- [transversal/rabo-de-video-campo-escondido.md](transversal/rabo-de-video-campo-escondido.md) — Rabo de vídeo: achar campo escondido em material entrelaçado 29i
- [transversal/raw-de-camera-e-sdk.md](transversal/raw-de-camera-e-sdk.md) — RAW de câmera (BRAW / R3D / ARRIRAW / X-OCN / Canon) — quando o SDK é inevitável, e quando não é
- [transversal/tamanho-de-arquivo-de-nle.md](transversal/tamanho-de-arquivo-de-nle.md) — Tamanho de arquivo de NLE — o que é projeto inteiro e o que é uma timeline (e quanta memória custa abrir)
- [transversal/taxas-de-quadro.md](transversal/taxas-de-quadro.md) — Taxas de quadro: timeline × material, áudio, compound — o que cada NLE faz
- [transversal/tempo-e-timecode.md](transversal/tempo-e-timecode.md) · [.json](transversal/tempo-e-timecode.json) — Tempo e timecode entre formatos
- [transversal/transcricao-por-palavra.md](transversal/transcricao-por-palavra.md) — Transcrição por palavra: como os NLEs acham a borda de cada palavra, e o que isso vale em português
- [transversal/ver-o-painel-servido-sem-o-nle.md](transversal/ver-o-painel-servido-sem-o-nle.md) — Ver o painel servido sem abrir o NLE — Chrome headless por CDP
- [transversal/entregas/README.md](transversal/entregas/README.md) — Entregas — o que as casas de pós pedem (módulo de análise de manuais)
- [transversal/entregas/lacunas.md](transversal/entregas/lacunas.md) — Entregas × apps — o que já atendemos e o que falta mapear (2026-10-04)
- [transversal/entregas/matriz.md](transversal/entregas/matriz.md) — Matriz de exigências de entrega — quem pede o quê (2026-10-04)
- [transversal/entregas/netflix-site-mapa.md](transversal/entregas/netflix-site-mapa.md) — Netflix Studio Partner Help Center — mapa do site (varredura completa, 2026-10-04)
- [transversal/entregas/fichas/casa-pos-5-edicao-de-som-2021.2.md](transversal/entregas/fichas/casa-pos-5-edicao-de-som-2021.2.md) — 1927 Audio — Especificações para edição de som, v2021.2
- [transversal/entregas/fichas/amazon-prime-video-video-requirements.md](transversal/entregas/fichas/amazon-prime-video-video-requirements.md) — Amazon Prime Video — Video requirements (Video Central, atualizado em 21/08/2026)
- [transversal/entregas/fichas/apple-tv-channels-subscription-video-spec.md](transversal/entregas/fichas/apple-tv-channels-subscription-video-spec.md) — Apple TV Channels — Subscription Video Asset Specification 1.11 (help.apple.com)
- [transversal/entregas/fichas/casa-pos-2-conform-avid.md](transversal/entregas/fichas/casa-pos-2-conform-avid.md) — casa-pos-2 — Manual de exportação para conform (Avid)
- [transversal/entregas/fichas/cbc-radio-canada-program-delivery-v5.1.md](transversal/entregas/fichas/cbc-radio-canada-program-delivery-v5.1.md) — CBC/Radio-Canada — Technical Specifications for Program Delivery v5.1 (21/09/2016)
- [transversal/entregas/fichas/channel4-dpp-as11-v5.2.md](transversal/entregas/fichas/channel4-dpp-as11-v5.2.md) — Channel 4 / DPP (Reino Unido) — entrega de programas como arquivos AS-11, v5.2 (UK DPP File v5.0 – 2017; C4 2022)
- [transversal/entregas/fichas/cinemateca-deposito-legal-portaria-221-2025.md](transversal/entregas/fichas/cinemateca-deposito-legal-portaria-221-2025.md) — Cinemateca Brasileira — depósito legal (Portaria MinC nº 221, 27/06/2025, Anexo II)
- [transversal/entregas/fichas/discovery-global-tech-specs-v6.md](transversal/entregas/fichas/discovery-global-tech-specs-v6.md) — Discovery (hoje Warner Bros. Discovery) — Global Technical Specifications v6, resumo de uma página (04/05/2020)
- [transversal/entregas/fichas/casa-pos-4-som-2026.md](transversal/entregas/fichas/casa-pos-4-som-2026.md) — CASA-POS-4 (estúdio de som) — Manual de envio para pós-produção de som, 2026
- [transversal/entregas/fichas/dpp-as11-uk.md](transversal/entregas/fichas/dpp-as11-uk.md) — DPP (Reino Unido) — entrega de arquivo AS-11 (apresentação PRESTO4U, 23/09/2014)
- [transversal/entregas/fichas/ebc-nor-704-tv-publica.md](transversal/entregas/fichas/ebc-nor-704-tv-publica.md) — EBC (TV Brasil) — NOR 704: formato padrão de entrega em alta definição (06/06/2019)
- [transversal/entregas/fichas/ebu-r128-loudness.md](transversal/entregas/fichas/ebu-r128-loudness.md) — EBU R 128 — normalização de loudness e nível máximo (R 128-2023, V5)
- [transversal/entregas/fichas/hbo-max-av-specs-marca.md](transversal/entregas/fichas/hbo-max-av-specs-marca.md) — HBO Max — A/V Specs (brand.hbomax.com) — relevância BAIXA para pós
- [transversal/entregas/fichas/casa-pos-6-producao-u.md](transversal/entregas/fichas/casa-pos-6-producao-u.md) — −12dB (CIDADE-V) — requisitos de pós de som e teste de workflow, "PRODUCAO-U" (25/03/2026)
- [transversal/entregas/fichas/netflix-npc-sdr-prores-v1.0.md](transversal/entregas/fichas/netflix-npc-sdr-prores-v1.0.md) — Netflix — SDR ProRes 422 HQ Spec for NPC (não final), v1.0 (06/04/2026)
- [transversal/entregas/fichas/netflix-pix-v12.md](transversal/entregas/fichas/netflix-pix-v12.md) — Netflix — Pix Information v12 (PT-BR, 2021) + Locked Cut Deliverables v3.0 (2019)
- [transversal/entregas/fichas/netflix-studio-partner-site.md](transversal/entregas/fichas/netflix-studio-partner-site.md) — Netflix — Studio Partner Help Center / Knowledge Hub (site público, lido em 2026-10-04)
- [transversal/entregas/fichas/paramount-anz-network10-technical-delivery-2026.md](transversal/entregas/fichas/paramount-anz-network10-technical-delivery-2026.md) — Paramount ANZ / Network 10 (Austrália) — Technical Delivery Specification 2026 (Domestic 1.0, International 1.2)
- [transversal/entregas/fichas/pbs-tos-e-pbsd-global-specs.md](transversal/entregas/fichas/pbs-tos-e-pbsd-global-specs.md) — PBS (EUA) — TOS Submission (2020) e PBS Distribution Global Technical Specifications (2025-10-09)
- [transversal/entregas/fichas/estudio-n-picture-handover.md](transversal/entregas/fichas/estudio-n-picture-handover.md) — ESTUDIO-N (Nova Zelândia) — Handover de imagem, cor e som (v1, 14/11/2022)
- [transversal/entregas/fichas/casa-pos-1-conform-v1.5.md](transversal/entregas/fichas/casa-pos-1-conform-v1.5.md) — CASA-POS-1 — Manual de Conform v1.5 (casa de finalização e cor)
- [transversal/entregas/fichas/casa-pos-1-netflix-offline-online-v8.md](transversal/entregas/fichas/casa-pos-1-netflix-offline-online-v8.md) — CASA-POS-1 — Guia Offline ⟶ Online para projetos Netflix (MPS), v8 (jul/2024)
- [transversal/entregas/fichas/empresa-p-dcp-dsm.md](transversal/entregas/fichas/empresa-p-dcp-dsm.md) — EMPRESA-P (Burbank) — especificações do Digital Source Master para DCP
- [transversal/entregas/fichas/rte-guide-commissioned-programmes.md](transversal/entregas/fichas/rte-guide-commissioned-programmes.md) — RTÉ (Irlanda) — A Guide to Commissioned Programmes (técnico, 2019)
- [transversal/entregas/fichas/svt-file-delivery-e-arquivo.md](transversal/entregas/fichas/svt-file-delivery-e-arquivo.md) — SVT (Suécia) — entrega de programas como arquivo v5.1 (mar/2021) e entrega para MAM/arquivo v2.7
- [transversal/entregas/fichas/telepacifico-protocolo-2025.md](transversal/entregas/fichas/telepacifico-protocolo-2025.md) — Telepacífico (Colômbia, TV pública regional) — Protocolo de entrega 2025
- [transversal/entregas/fichas/casa-pos-3-conform-avid.md](transversal/entregas/fichas/casa-pos-3-conform-avid.md) — CASA-POS-3 — Manual de exports para conform (Avid)
- [transversal/entregas/fichas/estudio-o-sound-editorial-turnover.md](transversal/entregas/fichas/estudio-o-sound-editorial-turnover.md) — estudio-o (EUA) — Sound Editorial Turnover Specifications
- [transversal/entregas/fichas/uktv-acquisitions-technical-delivery-2026.md](transversal/entregas/fichas/uktv-acquisitions-technical-delivery-2026.md) — UKTV (Reino Unido) — Acquisitions Technical Delivery Specification 2026
- [transversal/paginas/LEIA-ME.md](transversal/paginas/LEIA-ME.md) — Páginas (artefatos) da família — o design system do autor

## Segurança

maturidade: **alta (todo achado reproduzido)**

- dados (para os apps): [checklist.json](seguranca/dados/checklist.json)
- [seguranca/README.md](seguranca/README.md) — Segurança de apps de post — o que se erra e como se fecha

## Estudos


### [Estudo: EDL para o som — onde a informação se perde entre a montagem e a casa de som](estudos/edl-para-o-som/)
- [estudos/edl-para-o-som/HANDOFF.md](estudos/edl-para-o-som/HANDOFF.md) — HANDOFF do estudo — a 2ª metade: tudo até o PRO TOOLS
- [estudos/edl-para-o-som/LEIA-ME.md](estudos/edl-para-o-som/LEIA-ME.md) — Estudo: EDL para o som — onde a informação se perde entre a montagem e a casa de som
- [estudos/edl-para-o-som/proposta/PLANO.md](estudos/edl-para-o-som/proposta/PLANO.md) — EDL para o som: onde a fonte se perde — proposta (2026-11-25)

## Propostas (registro de decisões da família)


### [HANDOFF — KIT ABERTO DOS NLEs (retomar daqui; 2026-12-01, manhã, WINDOWS)](propostas/2026-11-23-pacote-aberto/)
- [propostas/2026-11-23-pacote-aberto/HANDOFF.md](propostas/2026-11-23-pacote-aberto/HANDOFF.md) — HANDOFF — KIT ABERTO DOS NLEs (retomar daqui; 2026-12-01, manhã, WINDOWS)
- [propostas/2026-11-23-pacote-aberto/LISTA-DE-BLOQUEIO.md](propostas/2026-11-23-pacote-aberto/LISTA-DE-BLOQUEIO.md) — Lista de bloqueio (fase 2 do kit aberto, 23/11)
- [propostas/2026-11-23-pacote-aberto/PROPOSTA.md](propostas/2026-11-23-pacote-aberto/PROPOSTA.md) — Proposta — o kit aberto: banco, piloto, vigia, laboratório e Ciclo Assist no GitHub (2026-11-23)
- [propostas/2026-11-23-pacote-aberto/RELATORIO-ENSAIO-1.md](propostas/2026-11-23-pacote-aberto/RELATORIO-ENSAIO-1.md) — Relatório da exportação pública (rodada de ensaio — nada foi publicado)
- [propostas/2026-11-23-pacote-aberto/RELATORIO-ENSAIO-2.md](propostas/2026-11-23-pacote-aberto/RELATORIO-ENSAIO-2.md) — Relatório da exportação pública (rodada de ensaio — nada foi publicado)
- [propostas/2026-11-23-pacote-aberto/RELATORIO-ENSAIO-3.md](propostas/2026-11-23-pacote-aberto/RELATORIO-ENSAIO-3.md) — Relatório da exportação pública — 3º ensaio (2026-11-24; nada foi publicado)
- [propostas/2026-11-23-pacote-aberto/RELATORIO-ENSAIO-4.md](propostas/2026-11-23-pacote-aberto/RELATORIO-ENSAIO-4.md) — Relatório da exportação pública — 4º ensaio (2026-11-24, a forma da fase 3; nada foi publicado)

### [Proposta — contribuir sem conta no GitHub (2026-12-09) — NO AR](propostas/2026-12-09-contribuir-sem-github/)
- [propostas/2026-12-09-contribuir-sem-github/PROPOSTA.md](propostas/2026-12-09-contribuir-sem-github/PROPOSTA.md) — Proposta — contribuir sem conta no GitHub (2026-12-09) — NO AR

## Skills

- [skills/MAQUINA-NOVA.md](skills/MAQUINA-NOVA.md) — Máquina nova: baixar e ligar as skills da família

### [Desenvolver na Ciclo Media: o banco primeiro](skills/ciclo-media-dev/)
- [skills/ciclo-media-dev/SKILL.md](skills/ciclo-media-dev/SKILL.md) — Desenvolver na Ciclo Media: o banco primeiro

### [SKILL](skills/emissora-secdev-skill/)
- [skills/emissora-secdev-skill/SKILL.md](skills/emissora-secdev-skill/SKILL.md) — SKILL
- [skills/emissora-secdev-skill/secguide.md](skills/emissora-secdev-skill/secguide.md) — Emissora Secure Development Guide

### [Pilotar: o Claude operando a máquina](skills/piloto/)
- [skills/piloto/SKILL.md](skills/piloto/SKILL.md) — Pilotar: o Claude operando a máquina
