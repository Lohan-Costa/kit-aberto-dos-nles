# Premiere 26.0.2: efeitos do Track Mixer lidos do .prproj e ajustados pela tela, multicâmera por áudio com relógios diferentes, vazamento entre microfones e marcadores com duração sem a extensão

- Programa e versão: Adobe Premiere Pro 26.0.2 (interface em inglês)   - Sistema: macOS 27.2 (Apple M5 Pro, Retina 5K)
- Confiança: confirmado neste ambiente, mas medido em MATERIAL REAL de trabalho (programa conversado de 77 min, 3 vozes em microfones de mesa, 3 câmeras de celular + gravador multicanal), não em mídia sintética. Falta reproduzir no laboratório.
- Como reproduzir: os passos estão em cada seção. Para o laboratório: duas fontes longas (≥ 60 min) com o mesmo tom de referência e relógios deslocados de 30–50 ppm (`asetrate`) bastam para a multicâmera; uma sequência de 48 kHz com Parametric EQ e Dynamics nas trilhas basta para o mixer.

## O que se viu

### 1. Multicâmera por áudio: a deriva de relógio NÃO é compensada
- O "Create Multi-Camera Source Sequence" com sync por áudio aplica UM deslocamento por fonte. Com câmeras e gravador de relógios diferentes, a diferença cresce linearmente ao longo do programa.
- Conserto que funcionou: uma cópia do WAV do gravador no relógio das câmeras, antes de criar a multicâmera: `aresample=192000,asetrate=<192000×(1+deriva)>,aresample=48000` (o `asetrate` só aceita inteiro; a 192 kHz o arredondamento dá 0,6 ppm). O ffmpeg do Homebrew não tem soxr ("Requested resampling engine is unavailable").
- Diálogo (en): Audio › Sequence Settings "Camera 1" + Audio Channels Preset "Mono" põe o WAV multicanal uma trilha por canal (A1…An) e o som de cada câmera depois. A ordem dos ângulos saiu igual à ordem alfabética da bin (que era também a da seleção; qual das duas manda não foi separado) — prefixar CAM1_…CAM4_ resolveu.
- Option+clique seleciona um canal só de um WAV multicanal na timeline (os canais vêm ligados); Delete apaga só ele; Sequence › Delete Tracks › "All Empty Tracks" fecha os buracos.

### 2. Efeitos do Track Mixer no .prproj
- Efeito identificado pelo `FilterMatchName`: `1eee85a7-3087-439e-906d-dc6204330e25` = Dynamics; `8edcd326-33de-4a4d-985b-f1bf48ed1427` = Parametric Equalizer; `43f746b7-b34e-402b-8fb4-479cf3466264` = Loudness Meter.
- Dynamics: o `OpaqueData` é um struct little-endian de 60 bytes, `<I?ffff?fffff?ff?ff`: cabeçalho; AutoGate (ligado, limiar, ataque, release, hold); Compressor (ligado, limiar, razão, ataque, release, make-up); Expander (ligado, limiar, razão); Limiter (ligado, limiar, release). Valores em dB/ms reais.
- Parametric EQ: o `OpaqueData` é um XML com uma `ParamList` de floats normalizados. Ganho = (v − 0,5) × 96 dB; largura = v × 10000 Hz (índices 32–36 = bandas 1–5); **frequência = 20 + v × (Nyquist − 20)**: 22030 numa sequência de 44,1 kHz e **23980 numa de 48 kHz** (com 22030 os valores numa sequência de 48 kHz saíam 8 % baixos).

### 3. Mexer nos efeitos pela tela (sem a extensão)
- Window › Audio Track Mixer pelo nome do menu; duplo clique no NOME do efeito no slot abre "Track Fx Editor - <efeito>: <trilha>, Slot n". Nunca o botão abaixo dos slots.
- Clique no número azul abre um campo com o valor selecionado; digitar + Enter grava. Decimal com vírgula ("13,5") num sistema em pt-BR.
- ⛔ Na Parametric EQ, depois de um Enter o campo anterior continua com foco e o PRÓXIMO clique só tira o foco: digitar em seguida grava no campo ANTERIOR. Numa rodada sem foto entre os campos, um ganho foi a +48 dB e uma frequência a 20 Hz. Sequência segura: Enter → clique no rótulo "Frequency" → clique no campo → conferir a caixa aberta → digitar.
- ⚠️ O Enter também trocou o "Constant" de Width para Q (3 vezes, no 1º Enter depois de abrir a janela). Não muda a curva: as larguras ficam gravadas (conferido no `OpaqueData`).
- Tirar um efeito: setinha do slot → "None". Inserir: setinha de um slot vazio → categoria → efeito (mover o mouse na horizontal até o submenu antes de descer). O menu é uma janela à parte: a foto só da janela principal não o mostra.
- Clip › Replace Footage troca a mídia de uma multicâmera já montada sem refazer nada: todos os `ActualMediaFilePath` passam ao arquivo novo (mesma duração e nº de canais).

### 4. Vazamento entre microfones de mesa: o AutoGate não resolve
- Num microfone com ganho alto, a voz da pessoa ao lado chega com envelope no nível da fala baixa do dono (mediana −31 dBFS contra p10 −35 dBFS da fala dele). Limiares de −49 a −24 dB no AutoGate tiraram ≤ 1 dB do vazamento.
- O que funcionou, fora do NLE: abaixar 12 dB o canal sempre que outro microfone (já nivelado) está mais forte (janelas de 30 ms, antecipa 30 ms, segura 150 ms, solta 250 ms), gravar num WAV novo com os outros canais bit a bit iguais, e trocar por Replace Footage.
- Medir vazamento pela energia média, NÃO por LUFS integrado: o gate relativo da norma descarta os trechos que ficaram baixos e esconde o ganho.

### 5. Marcador de sequência com duração, sem a extensão
- Clique no timecode do painel da timeline (vira campo) → só os dígitos (`00070901`) + Enter → Markers › Add Marker → Markers › Edit Marker... (pelo nome do menu) → janela "Marker @ <TC>" com o Name em foco.
- Duration: clique no número azul, dígitos, confirmar com **Tab** (o Enter aperta o OK). Comments aceita acentos, aspas e URL digitados. Cor: clique no quadrado.
- Comentários de revisão num .docx (âncoras `commentRangeStart/End`) viram marcadores com a duração do trecho casando o texto comentado com o tempo das palavras de uma transcrição.

## O que se mediu (o número, o quadro)
- Deriva entre câmeras e gravador: 30,6 ppm (3,3 q em 77 min) e 48,7 ppm (5,2 q), linear (correlação por FFT em 5 pontos). Depois do WAV reamostrado: < 0,2 q em duas câmeras; a terceira 1,9 q residual, centrada à mão (±1 q). O Premiere bateu com a correlação externa dentro de 1 q.
- MakeUp digitado (17 / 1 / 13,5 / 20 dB) lido de volta no `OpaqueData` com o valor exato; o resto do struct intacto.
- EQ: 200 / 350 / 1800 / 3000 / 6000 / 16000 Hz, ganhos e larguras lidos de volta exatos com a escala de 48 kHz.
- Vazamento típico (blocos de 400 ms, mediana): −35 → −47 dB; a fala do dono −15,2 → −15,2 dB.
- 6 de 6 marcadores com `mName`, `mComment`, `mStartTime` e `mDuration` exatos no `DVAMarker` do .prproj salvo.

## O que não se mediu
- Nada disso foi refeito com mídia sintética nem em Windows.
- Se a ordem dos ângulos da multicâmera segue o nome na bin ou a ordem da seleção.
- Por que o Enter troca o Constant da EQ (e se troca sempre).
- A faixa inteira do ganho de saída da EQ (só 0,6667 = 0 dB).
