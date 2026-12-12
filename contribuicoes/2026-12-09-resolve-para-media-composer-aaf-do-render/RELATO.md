# Resolve Studio 21.1 → Media Composer 2026.8 (macOS): o AAF de timeline deixa a imagem offline, o AAF do render deixa online; "Use unique filenames", a fita vazia e o "Reel Name" que a API não grava

- Programa e versão: DaVinci Resolve Studio 21.1 (API Python externa e tela) · Avid Media Composer 2026.8            - Sistema: macOS 26, Apple Silicon (Mac mini)
- Confiança: confirmado nesta máquina, numa diária real de 67 clipes (câmera Sony 4K em XAVC, 23,976; projeto Avid 1920×1080 a 23,976). A causa da pasta não numérica: hipótese forte. A regra da pasta raiz com sufixo (item 9): inferido, deduzida de uma árvore de mídia existente. Não foi reproduzido com mídia sintética do laboratório (ver "O que não se mediu").
- Crédito: @sergioazev
- Como reproduzir: os passos abaixo. Com o laboratório, o ponto de partida seria o `B01_MOV-PRORES.mov` (receita `receitas/base/B01.json`) renderizado no Resolve pelo preset de render `AVID AAF`; isso não foi feito.

## O que se viu

O fluxo: proxies DNxHR LB em MXF OP-Atom renderizados no Resolve, gravados numa subpasta de `Avid MediaFiles/MXF/`, e a entrada no Media Composer por AAF.

1. **AAF exportado de uma TIMELINE do Resolve (pela API e pelo menu): no Media Composer o som ficou online e a imagem ficou OFFLINE.** Lendo o AAF e os MXF por dentro: os três arquivos de um clipe gravado pelo Resolve (`<clipe>.mxf`, `<clipe>_A01.mxf`, `<clipe>_A02.mxf`) compartilham um único UMID de material. No AAF da timeline, o master de som usa esse UMID; o master de imagem usa outro, próprio do Resolve.
2. **AAF gerado JUNTO COM O RENDER, pelo preset de render `AVID AAF`: imagem online e som online**, com um master por clipe e o UMID igual ao do MXF.
3. **"Use unique filenames" marcado é o que acrescenta o prefixo `V1-0001_` ao nome do arquivo** nesse preset. Com a caixa DESMARCADA o nome sai limpo (`<clipe>.mxf`). Pela API não achei chave que desmarque, e recarregar o preset pela API marca de novo. Foi desmarcado pela tela. (O banco registra o nome `V1-0001_<clipe>` do preset de fábrica em `plugins/resolve-scripting/api-scripting.md`; este relato diz qual caixa o causa.)
4. **Sem preset, o render pela API acrescenta o número do quadro inicial** ao nome do arquivo e ao nome interno do clipe (o banco já registra isso; aqui se repetiu no 21.1, macOS).
5. **A mob de fita (tape/reel) sai com o nome VAZIO no AAF desse preset.** No Media Composer a coluna Tape fica sem o nome do clipe.
6. **"Reel Name" não é gravável pela API do Resolve 21.1:** a chamada devolve `True` e nada é gravado.
7. **Contorno para a fita:** uma CÓPIA do AAF com a mob de fita preenchida com o nome do clipe (script `aaf_nome_de_fita.py`, com `pyaaf2`). O original fica intacto. Com essa cópia, a coluna Tape mostra o nome do clipe.
8. **Importar só o índice `.mdb` trouxe apenas o áudio**, nos casos testados.
9. **Pasta de mídia:** numa subpasta de `MXF/` com letras e sublinhado no nome o Media Composer não criou `msmMMOB.mdb` nem `msmFMID.pmr`, com o programa rodando. Com o nome trocado para só números, indexou. (O banco já tem a regra da pasta numérica em `protocolos/msm/README.md`; aqui se repetiu no 2026.8, macOS.) E, inferido de uma árvore de mídia existente (não testado à parte): a pasta raiz renomeada com sufixo (`Avid MediaFiles#<projeto>`) fica desativada; só vale a pasta chamada exatamente `Avid MediaFiles`.
10. **O Resolve juntou sozinho** `<clipe>.mxf`, `<clipe>_A01.mxf` e `<clipe>_A02.mxf` num único item de vídeo com dois canais de som, ao importar os MXF.
11. **A API do Resolve não expõe as opções de conform** ("Assist using reel names from…"): 158 chaves de configuração do projeto lidas, nenhuma sobre rolo ou conform. Fica como conferência manual.

## O que se mediu (o número, o quadro)

- Diária inteira: 67 clipes → 201 arquivos MXF, 36 GB, 52 min 39 s de render.
- Os 67 proxies conferidos contra os originais: mesma contagem de quadros, 1920×1080, 23,976, sem divergência.
- UMID do master no AAF do render igual ao do MXF: 67 de 67. Nome interno limpo: 67 de 67.
- No Media Composer: imagem online, som online, 67 masters, coluna Tape com o nome do clipe (com a cópia do AAF do item 7).
- A cópia do AAF: 336 mobs antes e depois, mesmos ids e tipos, 67 nomes alterados (as 67 fitas).
- Pasta não numérica sem índice: vista em duas árvores de mídia e num piloto (amostra pequena).

## O que não se mediu

- Outras versões do Resolve e do Media Composer, e o Windows.
- O caso com mídia sintética do laboratório.
- O AAF ORIGINAL do preset (sem a cópia do item 7) importado na diária inteira: a coluna Tape com o nome do clipe só foi vista com a cópia.
- O som não foi ouvido: "online" foi visto pelas ondas dos canais na bin.
- A entrada do som direto (WAV) depois da imagem.
- A causa exata de a pasta não numérica ficar sem índice.
