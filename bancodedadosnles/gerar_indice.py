"""Gera o INDEX.md do banco: UMA linha por arquivo (o título dele), agrupada por pasta, com um topo curto escrito aqui.

Decisão do autor (2026-12-06): o leitor do banco é a IA (o humano lê pelo site do kit), e a quantidade de informação não
pode virar vilã — o índice é um MAPA, não uma segunda cópia do conteúdo. O detalhe mora no arquivo do assunto; o título
do arquivo é a linha do índice (título bom = índice bom). O índice antigo, de parágrafos, está em
`historico/INDEX-ate-2026-12-06.md`.

    python3 gerar_indice.py            # reescreve o INDEX.md
    python3 gerar_indice.py --conferir # sai 1 se o INDEX.md está desatualizado (para o gancho/CI)
"""
from __future__ import annotations

import os
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
AREAS = [("protocolos", "Protocolos — formatos de arquivo"), ("plugins", "Plugins e APIs dos NLEs"),
         ("transversal", "Transversal — o que não pertence a um formato só"), ("seguranca", "Segurança"),
         ("estudos", "Estudos"), ("propostas", "Propostas (registro de decisões da família)"), ("skills", "Skills")]
#: a maturidade de cada pasta (vinha das seções do índice antigo; atualize aqui quando mudar)
MATURIDADE = {
    "protocolos/edl": "inicial (1 sequência medida)", "protocolos/prmf": "leitura confirmada", "protocolos/aaf": "alta",
    "protocolos/avb": "alta", "protocolos/msm": "média-alta (leitura do `.mdb` confirmada)",
    "protocolos/prproj": "alta (escrita confirmada)", "protocolos/drt-drp": "média", "protocolos/mxf": "média (parcial)",
    "protocolos/fle": "baixa (spec lida, nada medido)", "protocolos/otio": "baixa (stub)",
    "protocolos/projeto-avid": "média (formato confirmado; semântica do lock por relato)",
    "plugins/premiere-cep": "alta (painel validado)", "plugins/resolve-scripting": "média-alta (montagem validada em produção)",
    "plugins/avid-panel-sdk": "alta (API em uso numa integração de produção)",
    "plugins/baselight": "baixa (doc oficial lida, nada medido)", "seguranca": "alta (todo achado reproduzido)"}
FORA = {"fontes.md"}   # o registro de fontes de cada pasta: citado uma vez no topo, não linha a linha

TOPO = """# INDEX — o mapa do banco (gerado por `gerar_indice.py`; não edite à mão)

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
"""


def titulo(caminho: str) -> str:
    try:
        with open(caminho, encoding="utf-8", errors="replace") as f:
            for linha in f:
                if linha.startswith("# "):
                    return re.sub(r"\s+", " ", linha[2:].strip())[:160]
    except OSError:
        pass
    return os.path.splitext(os.path.basename(caminho))[0]


def arquivos(pasta: str) -> list[str]:
    out = []
    for d, subs, nomes in os.walk(os.path.join(AQUI, pasta)):
        subs[:] = sorted(s for s in subs if not s.startswith((".", "_")) and s != "__pycache__")
        for n in sorted(nomes):
            if n.endswith(".md") and not n.startswith("._") and n not in FORA:
                out.append(os.path.relpath(os.path.join(d, n), AQUI))
    return out


def gerar() -> str:
    linhas = [TOPO]
    for area, nome in AREAS:
        if not os.path.isdir(os.path.join(AQUI, area)):
            continue
        linhas.append(f"\n## {nome}\n")
        grupos: dict[str, list[str]] = {}
        for a in arquivos(area):
            partes = a.split(os.sep)
            chave = os.sep.join(partes[:2]) if len(partes) > 2 and area in ("protocolos", "plugins", "estudos", "propostas", "skills") else area
            grupos.setdefault(chave, []).append(a)
        for chave in sorted(grupos):
            if chave != area:
                leia = next((x for x in grupos[chave] if os.path.basename(x) in ("README.md", "LEIA-ME.md", "SKILL.md")), grupos[chave][0])
                mat = MATURIDADE.get(chave.replace(os.sep, "/"))
                linhas.append(f"\n### [{titulo(os.path.join(AQUI, leia))}]({chave.replace(os.sep, '/')}/)" + (f" · maturidade: **{mat}**" if mat else ""))
            elif MATURIDADE.get(area):
                linhas.append(f"maturidade: **{MATURIDADE[area]}**\n")
            dados = os.path.join(AQUI, chave, "dados") if chave != area else os.path.join(AQUI, area, "dados")
            if os.path.isdir(dados):
                ds = sorted(n for n in os.listdir(dados) if not n.startswith((".", "_")) and not n.endswith(".md"))
                if ds:
                    base = os.path.relpath(dados, AQUI).replace(os.sep, "/")
                    linhas.append("- dados (para os apps): " + " · ".join(f"[{n}]({base}/{n})" for n in ds))
            for a in grupos[chave]:
                r = a.replace(os.sep, "/")
                j = os.path.splitext(a)[0] + ".json"
                extra = f" · [.json]({j.replace(os.sep, '/')})" if os.path.exists(os.path.join(AQUI, j)) else ""
                linhas.append(f"- [{r}]({r}){extra} — {titulo(os.path.join(AQUI, a))}")
    return "\n".join(linhas).rstrip() + "\n"


if __name__ == "__main__":
    novo = gerar()
    alvo = os.path.join(AQUI, "INDEX.md")
    if "--conferir" in sys.argv:
        atual = open(alvo, encoding="utf-8").read() if os.path.exists(alvo) else ""
        sys.exit(0 if atual == novo else 1)
    with open(alvo, "w", encoding="utf-8", newline="\n") as f:
        f.write(novo)
    print(f"INDEX.md: {novo.count(chr(10))} linhas, {len(novo.encode())} bytes")
