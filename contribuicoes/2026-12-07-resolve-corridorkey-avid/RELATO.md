# Resolve Studio 21.2.1: CorridorKey 2 no Fusion pela API externa e entrega ao Avid em ProRes 4444 com alpha, do clipe nativo sem o retime, com handles

- Programa e versão: DaVinci Resolve Studio 21.2.1.7 (API externa, Python 3.9 do sistema); OFX CorridorKey 2.0.0.216   - Sistema: macOS 27.2 (Apple M5 Pro)
- Confiança: confirmado neste ambiente em MATERIAL REAL (21 retratos contra pano verde, DNxHD 36 1080p24, com retime na timeline), não em mídia sintética. Falta reproduzir no laboratório (um quadro sintético com fundo verde chapado e uma figura bastaria para o encadeamento; a qualidade do recorte depende do material).
- Como reproduzir: os passos estão abaixo.

## O que se viu
- O OFX aparece no Fusion como `ofx.com.corridordigital.corridorkey2` (achado por `fusion.GetRegList(1)` filtrando o nome). `comp.AddTool("ofx.com.corridordigital.corridorkey2", -32768, -32768)` cria o nó sem diálogo.
- Entradas `Source`, `AlphaHint`, `EffectMask`; saída `Output`. Controles por ID: `useAlphaHint`, `hintTrust`, `modelHintTrust`, `useTimeAwareness`/`window` (exigem o Render do plugin), `despill`, `outputMode`, `cacheFolder`; status em `status`, `shotStatus`, `guideSource`.
- `item.AddFusionComp()` num clipe sem composição devolve a comp com `MediaIn1`→`MediaOut1` do clipe e aceita `AddTool`/`ConnectInput` direto.
- `MatteControl`: a entrada da máscara de lixo é **`Garbage.Matte`**. `GarbageMatte` não existe, e o `SetInput`/`ConnectInput` num ID inexistente NÃO dá erro. Funcionou `RectangleMask` com `Invert = 1` → `Garbage.Matte`. O retângulo não invertido com `Garbage.MaskInverted = 1` não cortou nada (causa não isolada).
- O still da página Color (`OpenPage("color")` → `ExportCurrentFrameAsStill`) acompanha as mudanças feitas pela API na composição.
- ⛔ Não há ajuste de render que ignore o retime (nada de velocidade nas chaves de `RenderSettings` do `.pyi` do 21.2). Caminho medido: timeline NOVA com cada clipe a 100% (`AppendToTimeline` com `startFrame = GetSourceStartFrame() − H`, `endFrame = GetSourceEndFrame() + H`, presos a 0 e ao nº de quadros) + a composição remontada copiando os valores dos nós → render clipe a clipe `("mov","ProRes4444")`, `ExportAlpha True`, `AlphaMode 0` (premultiplicado), `ExportAudio False`. A timeline original fica intocada.
- Re-render de um clipe só no modo clipe a clipe: `AddRenderJob` com `SelectAllFrames False`, `MarkIn = item.GetStart()`, `MarkOut = item.GetEnd() − 1` → sai só ele, com o MESMO nome (o sufixo é o TC de entrada em quadros) e o mesmo TC: dá para substituir pelo nome.
- ⚠️ Conferir o recorte pelo ALPHA do render (`alphaextract`), não pelo brilho do still: roupa escura passou por "fundo" no still e escondeu um contato do corpo com a borda da máscara.

## O que se mediu (o número, o quadro)
- 21 de 21 clipes (ffprobe): `prores` perfil 4444, `yuva444p12le`, nº de quadros exato, TC do arquivo = TC da fonte + `startFrame`; tarjas pretas da fonte com alpha 0.
- Ajustes padrão do CorridorKey, sem Alpha Hint e sem o Render do plugin: 0 px de fundo verde no still dos 21 planos (o verde que restou era figurino).
- Custo: ~1 quadro/s (1.045 quadros em 959 s). `IsRenderingInProgress` com espera de 15 min não bastou; `GetRenderJobStatus` (`Complete`, `TimeTakenToRenderInMs`) respondeu.
- Alpha premultiplicado importado no Media Composer sem franja (relato do editor; versão do MC não anotada).

## O que não se mediu
- Planos com movimento, cabelo solto ou verde sujo (o recorte padrão só foi visto em retrato parado).
- Os modos com Alpha Hint e com o Render do plugin (`processShot`).
- Windows.
