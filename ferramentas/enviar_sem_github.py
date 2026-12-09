"""enviar_sem_github.py — manda uma contribuição ao KIT ABERTO DOS NLEs SEM conta no GitHub (2026-12-09).

    python3 ferramentas/enviar_sem_github.py contribuicoes/<pasta>                      # mostra o que vai sair
    python3 ferramentas/enviar_sem_github.py contribuicoes/<pasta> --pode-enviar        # envia
    python3 ferramentas/enviar_sem_github.py contribuicoes/<pasta> --print janela.png --pode-enviar
    python3 ferramentas/enviar_sem_github.py --acompanhar <id>                          # o estado de um envio

O que vai: o `RELATO.md` da pasta (o título é a 1ª linha `# …`), os arquivos de TEXTO dela (código, teste sintético)
e, se houver, `JANELA.txt` (a descrição da janela de erro: programa e versão, sistema, título, texto exato, botões, o que
foi apertado, tamanho). Da tela, no máximo `--print`: UMA janela de erro recortada, PNG ou JPEG, até 600 KB, já
conferida com os olhos (sem nome de projeto, arquivo, pessoa ou máquina). Mídia e projetos de NLE não vão.

Para onde: a caixa de entrada do kit (uma planilha do mantenedor, por um endereço público). Quem envia não precisa de
conta nenhuma, e a caixa não recebe a identidade de quem envia: o crédito é o que estiver na linha `Crédito:` do relato.
Um mantenedor lê, reproduz no laboratório e traz para `contribuicoes/` (a quarentena) com a conta dele.

Antes de enviar, roda `ferramentas/varredura.py` na pasta: achou algo, não envia. Só a biblioteca padrão do Python.
"""
from __future__ import annotations

import argparse
import base64
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import uuid
import urllib.request

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

CAIXA = "https://script.google.com/macros/s/AKfycbzhEnvYaxnFAfD6rx307DK1k-qj8G6H8krPGRotlrY1YKM0_0ttZsPNeZiROOdFEtKR/exec"
TEXTO = {".md", ".txt", ".py", ".js", ".jsx", ".ts", ".json", ".sh", ".ps1", ".bat", ".command", ".swift", ".c", ".h",
         ".cpp", ".rs", ".toml", ".yml", ".yaml", ".csv", ".xml", ".cube", ".lua", ".gs"}
TETO_CODIGO = 45000
TETO_TEXTO = 20000
PRINT_MAX = 600 * 1024


def _ler(p: str) -> str:
    with open(p, encoding="utf-8", errors="replace") as f:
        return f.read()


def _campo(relato: str, nome: str) -> str:
    # o modelo põe dois campos numa linha ("- Programa e versão: X      - Sistema: Y")
    m = re.search(rf"(?:^|\s)-\s*{nome}\s*:\s*(.+?)(?=\s{{2,}}-\s|$)", relato, re.M | re.I)
    return m.group(1).strip() if m else ""


def montar(pasta: str, tipo: str, imagem: str | None) -> dict:
    rel = os.path.join(pasta, "RELATO.md")
    if not os.path.isfile(rel):
        raise SystemExit(f"falta {rel} (o modelo está em contribuicoes/LEIA-ME.md)")
    relato = _ler(rel)
    titulo = next((l[2:].strip() for l in relato.splitlines() if l.startswith("# ")), "")
    if not titulo:
        raise SystemExit("o RELATO.md precisa começar com '# <o assunto, em uma linha>'")
    codigo, fora = [], []
    for raiz, _d, arquivos in os.walk(pasta):
        for a in sorted(arquivos):
            if a in ("RELATO.md", "JANELA.txt", "ENVIO.json") or a.startswith("."):
                continue
            p = os.path.join(raiz, a)
            if os.path.splitext(a)[1].lower() in TEXTO:
                codigo.append(f"=== {os.path.relpath(p, pasta)} ===\n{_ler(p)}")
            else:
                fora.append(os.path.relpath(p, pasta))
    codigo_txt = "\n\n".join(codigo)
    if len(relato) > TETO_TEXTO or len(codigo_txt) > TETO_CODIGO:
        raise SystemExit(f"grande demais: relato {len(relato)}/{TETO_TEXTO}, código {len(codigo_txt)}/{TETO_CODIGO} "
                         "caracteres — corte ao essencial, ou mande pelo GitHub")
    janela = os.path.join(pasta, "JANELA.txt")
    corpo = {"tipo": tipo, "nonce": uuid.uuid4().hex, "titulo": titulo[:200], "texto": relato, "codigo": codigo_txt,
             "programa": _campo(relato, "Programa e versão")[:100], "sistema": _campo(relato, "Sistema")[:60],
             "credito": _campo(relato, "Crédito")[:100] or "anônimo",
             "janela": _ler(janela)[:4000] if os.path.isfile(janela) else ""}
    if imagem:
        dados = open(imagem, "rb").read()
        if len(dados) > PRINT_MAX:
            raise SystemExit(f"o print tem {len(dados) // 1024} KB; o teto é {PRINT_MAX // 1024} KB (recorte só a janela)")
        if not (dados[:8] == b"\x89PNG\r\n\x1a\n" or dados[:3] == b"\xff\xd8\xff"):
            raise SystemExit("o print tem de ser PNG ou JPEG")
        corpo["print_base64"] = base64.b64encode(dados).decode()
    return {"corpo": corpo, "fora": fora}


TENTATIVAS, PRAZO_S = 4, 30


def _pedir(url: str, corpo: dict | None = None) -> dict:
    """⚠️ MEDIDO (2026-12-09): o Google às vezes não responde (a chamada fica 45–150 s presa e o registro dele diz "Falha"
    de 0 s, sem rodar o script); na seguinte, ~3 s. Então: prazo curto e outra tentativa. O envio leva um `nonce` fixo, e a
    caixa devolve o mesmo id para ele — tentar de novo nunca grava duas vezes. O POST volta com um redirecionamento que o
    urllib segue como GET, que é o certo."""
    dados = json.dumps(corpo).encode("utf-8") if corpo is not None else None
    ultimo: Exception | None = None
    for i in range(TENTATIVAS):
        req = urllib.request.Request(url, data=dados, method="POST" if dados else "GET",
                                     headers={"Content-Type": "application/json", "User-Agent": "kit-aberto-dos-nles"})
        try:
            with urllib.request.urlopen(req, timeout=PRAZO_S) as r:
                return json.loads(r.read().decode("utf-8"))
        except (urllib.error.URLError, OSError) as e:
            ultimo = e
            if i + 1 < TENTATIVAS:
                print(f"  (a caixa não respondeu; tentando de novo, {i + 2} de {TENTATIVAS})")
                time.sleep(5)
    raise OSError(f"a caixa não respondeu em {TENTATIVAS} tentativas ({ultimo})")


def main() -> int:
    ap = argparse.ArgumentParser(description="contribuir ao kit sem conta no GitHub")
    ap.add_argument("pasta", nargs="?")
    ap.add_argument("--tipo", default="relato", choices=["relato", "investigacao"])
    ap.add_argument("--print", dest="imagem", help="a janela de erro, PNG/JPEG recortado, até 600 KB")
    ap.add_argument("--pode-enviar", action="store_true", help="a pessoa viu o conteúdo final e disse 'pode enviar'")
    ap.add_argument("--acompanhar", metavar="ID")
    a = ap.parse_args()
    if a.acompanhar:
        print(json.dumps(_pedir(f"{CAIXA}?id={a.acompanhar}"), ensure_ascii=False, indent=1))
        return 0
    if not a.pasta:
        ap.error("diga a pasta da contribuição (contribuicoes/<AAAA-MM-DD>-<assunto>)")
    aqui = os.path.dirname(os.path.abspath(__file__))
    v = subprocess.run([sys.executable, os.path.join(aqui, "varredura.py"), a.pasta])
    if v.returncode != 0:
        print("\n⛔ a varredura achou algo: resolva cada apontamento acima antes de enviar.")
        return 1
    m = montar(a.pasta, a.tipo, a.imagem)
    c = m["corpo"]
    print(f"\nTítulo: {c['titulo']}\nTipo: {c['tipo']} · Crédito: {c['credito']} · Programa: {c['programa'] or '-'} · "
          f"Sistema: {c['sistema'] or '-'}\nRelato: {len(c['texto'])} caracteres · Código: {len(c['codigo'])} caracteres"
          f" · Janela: {'sim' if c['janela'] else 'não'} · Print: {'sim' if a.imagem else 'não'}")
    if m["fora"]:
        print("Ficam de fora (não são texto): " + ", ".join(m["fora"]))
    if not a.pode_enviar:
        print("\nNada foi enviado. Mostre o conteúdo à pessoa; com o 'pode enviar' dela, rode de novo com --pode-enviar.")
        return 0
    try:
        r = _pedir(CAIXA, c)
    except (urllib.error.URLError, OSError, ValueError) as e:
        print(f"⛔ a caixa de entrada não respondeu: {e}")
        return 1
    if not r.get("ok"):
        print(f"⛔ a caixa recusou: {r.get('erro')}")
        return 1
    with open(os.path.join(a.pasta, "ENVIO.json"), "w", encoding="utf-8") as f:
        json.dump({"id": r["id"], "caixa": CAIXA}, f, ensure_ascii=False, indent=1)
    print(f"\n✅ enviado: id {r['id']} (guardado em ENVIO.json). Acompanhar: "
          f"python3 ferramentas/enviar_sem_github.py --acompanhar {r['id']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
