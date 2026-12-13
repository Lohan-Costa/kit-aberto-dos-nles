#!/usr/bin/env python3
"""fcp.py — falar com o Final Cut Pro POR FORA (macOS).

O Final Cut não tem API de edição. As três vias que existem, todas por fora:
  1. FCPXML  — gerar a timeline num arquivo e mandar o Final Cut importar (escrever);
               ler um FCPXML que ele exportou (ler).
  2. AppleScript — o dicionário (ProEditor.sdef) SÓ LÊ: bibliotecas, eventos, projetos,
               sequência (duração, tcStart). Serve para conferir que a importação chegou.
  3. O piloto do kit — para o que sobra (exportar, render, janelas). Só com "pode pilotar".

Comandos (só a biblioteca padrão; precisa do ffprobe no PATH):
  gerar     monta um FCPXML a partir de cortes em mídia (cada corte: arquivo#entrada#duracao, em quadros)
  validar   confere o FCPXML contra a DTD que vem DENTRO do Final Cut instalado (xmllint)
  ler       resume um FCPXML (aceita o pacote .fcpxmld / a pasta com Info.fcpxml)
  importar  manda o Final Cut abrir o FCPXML (open -b com.apple.FinalCutApp)
  listar    pergunta ao Final Cut, por AppleScript, que bibliotecas/eventos/projetos estão abertos

⛔ Segurança: `gerar` SEMPRE grava o elemento <library location=...> apontando para uma biblioteca
de TESTE. Medido no Final Cut 13.0: se essa biblioteca não existe, ele NÃO a cria; abre a janela
"Which library do you want to import … into?" listando as bibliotecas RECENTES da pessoa. Nessa
janela, nunca escolha uma biblioteca de trabalho: use "New…" ou "Cancel".
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import urllib.parse
import xml.etree.ElementTree as ET
from fractions import Fraction
from pathlib import Path

BUNDLE_ID = "com.apple.FinalCutApp"
VERSAO_PADRAO = "1.13"


# ---------- tempo racional (o FCPXML conta tempo como "n/ds") ----------

def t(fr: Fraction) -> str:
    fr = Fraction(fr)
    if fr == 0:
        return "0s"
    if fr.denominator == 1:
        return f"{fr.numerator}s"
    return f"{fr.numerator}/{fr.denominator}s"


def de_t(s: str | None) -> Fraction:
    if not s:
        return Fraction(0)
    s = s.strip().rstrip("s")
    return Fraction(s) if "/" in s else Fraction(s)


def tc(segundos: Fraction, quadro: Fraction) -> str:
    q = round(segundos / quadro)
    base = round(1 / quadro)
    ff = q % base
    ss = (q // base) % 60
    mm = (q // (base * 60)) % 60
    hh = q // (base * 3600)
    return f"{hh:02d}:{mm:02d}:{ss:02d}:{ff:02d}"


# ---------- ffprobe ----------

def sondar(caminho: Path) -> dict:
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-print_format", "json", "-show_streams", "-show_format", str(caminho)],
        capture_output=True, text=True, check=True).stdout
    d = json.loads(out)
    v = next((s for s in d["streams"] if s["codec_type"] == "video"), None)
    a = [s for s in d["streams"] if s["codec_type"] == "audio"]
    tc_tag = None
    for s in d["streams"]:
        tc_tag = tc_tag or s.get("tags", {}).get("timecode")
    tc_tag = tc_tag or d.get("format", {}).get("tags", {}).get("timecode")
    info = {
        "arquivo": caminho.resolve(),
        "duracao_s": Fraction(d["format"]["duration"]).limit_denominator(1_000_000),
        "video": None,
        "audio_canais": sum(int(s.get("channels", 0)) for s in a),
        "audio_taxa": int(a[0]["sample_rate"]) if a else 0,
        "tc": tc_tag,
    }
    if v:
        fps = Fraction(v["r_frame_rate"])
        info["video"] = {"w": int(v["width"]), "h": int(v["height"]), "quadro": 1 / fps,
                         "quadros": int(v.get("nb_frames") or round(info["duracao_s"] * fps))}
    return info


def tc_para_segundos(rotulo: str | None, quadro: Fraction) -> Fraction:
    if not rotulo:
        return Fraction(0)
    p = rotulo.replace(";", ":").split(":")
    hh, mm, ss, ff = (int(x) for x in p)
    base = round(1 / quadro)
    return (((hh * 60 + mm) * 60 + ss) * base + ff) * quadro


# ---------- gerar ----------

def nome_formato(w: int, h: int, quadro: Fraction) -> str:
    """Nome padrão do formato. Sem ele, o Final Cut 13.0 importa com o aviso
    'Encountered an unexpected value (format="r1")' (medido em 2026-12-13)."""
    fps = 1 / quadro
    rotulo = {Fraction(24000, 1001): "2398", Fraction(30000, 1001): "2997",
              Fraction(60000, 1001): "5994"}.get(fps, str(round(fps)))
    if (w, h) in ((1920, 1080), (1280, 720)):
        return f"FFVideoFormat{h}p{rotulo}"
    if (w, h) == (3840, 2160):
        return f"FFVideoFormat3840x2160p{rotulo}"
    return "FFVideoFormatRateUndefined"

def gerar(a) -> None:
    biblioteca = Path(a.biblioteca).expanduser().resolve()
    if biblioteca.suffix != ".fcpbundle":
        sys.exit("A biblioteca de teste tem de terminar em .fcpbundle (ex.: ~/Movies/TESTE KIT.fcpbundle).")
    if not biblioteca.exists():
        print(f"⚠️ {biblioteca.name} ainda não existe. O Final Cut 13.0 NÃO cria a biblioteca a partir do FCPXML:\n"
              "   ele abre a janela 'Which library…' (com as bibliotecas recentes). Crie-a uma vez no Final Cut\n"
              "   (Arquivo › Novo › Biblioteca) nesse caminho, ou escolha 'New…' nessa janela.")

    cortes = []
    for c in a.corte:
        partes = c.split("#")
        cam = Path(partes[0]).expanduser()
        if not cam.exists():
            sys.exit(f"Não achei a mídia: {cam}")
        cortes.append((cam, int(partes[1]) if len(partes) > 1 and partes[1] else 0,
                       int(partes[2]) if len(partes) > 2 and partes[2] else None))

    infos = {}
    for cam, _, _ in cortes:
        if cam not in infos:
            infos[cam] = sondar(cam)
    primeiro = infos[cortes[0][0]]
    if not primeiro["video"]:
        sys.exit("O primeiro corte precisa ter vídeo (é ele que define o formato da sequência).")
    fv = primeiro["video"]
    quadro = fv["quadro"]

    raiz = ET.Element("fcpxml", version=a.versao)
    res = ET.SubElement(raiz, "resources")
    ET.SubElement(res, "format", id="r1", name=nome_formato(fv["w"], fv["h"], quadro), frameDuration=t(quadro),
                  width=str(fv["w"]), height=str(fv["h"]))
    ids = {}
    for i, (cam, info) in enumerate(infos.items(), start=2):
        rid = f"r{i}"
        ids[cam] = rid
        vq = info["video"]["quadro"] if info["video"] else quadro
        inicio = tc_para_segundos(info["tc"], vq)
        attrs = {"id": rid, "name": cam.stem, "start": t(inicio), "duration": t(info["duracao_s"]),
                 "hasVideo": "1" if info["video"] else "0",
                 "hasAudio": "1" if info["audio_canais"] else "0"}
        if info["video"]:
            attrs.update(format="r1", videoSources="1")
        if info["audio_canais"]:
            attrs.update(audioSources="1", audioChannels=str(info["audio_canais"]), audioRate=str(info["audio_taxa"]))
        asset = ET.SubElement(res, "asset", **attrs)
        ET.SubElement(asset, "media-rep", kind="original-media",
                      src="file://" + urllib.parse.quote(str(info["arquivo"])))

    lib = ET.SubElement(raiz, "library", location="file://" + urllib.parse.quote(str(biblioteca)) + "/")
    ev = ET.SubElement(lib, "event", name=a.evento)
    proj = ET.SubElement(ev, "project", name=a.projeto)
    tc_ini = tc_para_segundos(a.tc_inicio, quadro)
    seq = ET.SubElement(proj, "sequence", format="r1", tcStart=t(tc_ini), tcFormat="NDF",
                        audioLayout="stereo", audioRate="48k")
    spine = ET.SubElement(seq, "spine")

    marcadores = []
    for m in a.marcador or []:
        q, _, texto = m.partition(":")
        marcadores.append((int(q) * quadro, texto or "marcador"))

    pos = Fraction(0)
    for cam, entrada_q, dur_q in cortes:
        info = infos[cam]
        vq = info["video"]["quadro"] if info["video"] else quadro
        ini_asset = tc_para_segundos(info["tc"], vq)
        entrada = entrada_q * quadro
        dur = (dur_q * quadro) if dur_q is not None else info["duracao_s"] - entrada
        if entrada + dur > info["duracao_s"]:
            sys.exit(f"O corte em {cam.name} passa do fim da mídia ({entrada_q}+{dur_q} quadros).")
        clipe = ET.SubElement(spine, "asset-clip", ref=ids[cam], name=cam.stem, offset=t(tc_ini + pos),
                              start=t(ini_asset + entrada), duration=t(dur), tcFormat="NDF")
        for (qm, texto) in marcadores:
            if pos <= qm < pos + dur:
                ET.SubElement(clipe, "marker", start=t(ini_asset + entrada + (qm - pos)),
                              duration=t(quadro), value=texto)
        pos += dur
    seq.set("duration", t(pos))

    ET.indent(raiz, space="    ")
    corpo = ET.tostring(raiz, encoding="unicode")
    saida = Path(a.saida).expanduser()
    saida.parent.mkdir(parents=True, exist_ok=True)
    saida.write_text('<?xml version="1.0" encoding="UTF-8"?>\n<!DOCTYPE fcpxml>\n' + corpo + "\n", encoding="utf-8")
    print(f"FCPXML {a.versao} gravado: {saida.resolve()}")
    print(f"  {len(cortes)} cortes · {tc(tc_ini, quadro)} → {tc(tc_ini + pos, quadro)} · {round(pos / quadro)} quadros")
    print(f"  biblioteca de teste: {biblioteca}")


# ---------- validar / ler ----------

def documento(caminho: Path) -> Path:
    caminho = Path(caminho).expanduser()
    if caminho.is_dir():  # .fcpxmld (FCP) ou a "pasta FCPXML" do Resolve
        return caminho / "Info.fcpxml"
    return caminho


def app_fcp() -> Path | None:
    r = subprocess.run(["mdfind", f"kMDItemCFBundleIdentifier == '{BUNDLE_ID}'"], capture_output=True, text=True)
    for linha in r.stdout.splitlines():
        if linha.endswith(".app"):
            return Path(linha)
    return None


def validar(a) -> None:
    doc = documento(a.fcpxml)
    versao = ET.parse(doc).getroot().get("version")
    app = app_fcp()
    if not app:
        sys.exit("Não achei o Final Cut instalado (é dele que vem a DTD).")
    dtd = app / f"Contents/Frameworks/Interchange.framework/Versions/A/Resources/FCPXMLv{versao.replace('.', '_')}.dtd"
    if not dtd.exists():
        sys.exit(f"Este Final Cut não traz a DTD da versão {versao}: {dtd.name}")
    r = subprocess.run(["xmllint", "--noout", "--dtdvalid", dtd.as_uri(), str(doc)], capture_output=True, text=True)
    if r.returncode == 0:
        print(f"✔ válido contra {dtd.name} ({app.name})")
    else:
        print(r.stderr.strip())
        sys.exit(f"✘ inválido contra {dtd.name}")


def ler(a) -> None:
    raiz = ET.parse(documento(a.fcpxml)).getroot()
    print(f"FCPXML {raiz.get('version')}")
    fmts = {f.get("id"): f for f in raiz.iter("format")}
    assets = {x.get("id"): x for x in raiz.iter("asset")}
    for proj in raiz.iter("project"):
        seq = proj.find("sequence")
        f = fmts.get(seq.get("format"))
        q = de_t(f.get("frameDuration")) if f is not None and f.get("frameDuration") else Fraction(1, 25)
        ini = de_t(seq.get("tcStart"))
        print(f"projeto «{proj.get('name')}» · {f.get('width') if f is not None else '?'}x"
              f"{f.get('height') if f is not None else '?'} · {round(1 / q, 3)} qps · "
              f"{tc(ini, q)} + {round(de_t(seq.get('duration')) / q)} quadros")
        spine = seq.find("spine")
        for el in list(spine) if spine is not None else []:
            ref = assets.get(el.get("ref"))
            fonte = ref.find("media-rep").get("src") if ref is not None and ref.find("media-rep") is not None else ""
            off, dur = de_t(el.get("offset")), de_t(el.get("duration"))
            print(f"  {el.tag:11} {tc(off, q)}–{tc(off + dur, q)}  «{el.get('name')}»  "
                  f"fonte TC {tc(de_t(el.get('start')), q)}  {urllib.parse.unquote(fonte).replace('file://', '')}")
            for m in el.iter("marker"):
                print(f"      marcador «{m.get('value')}» em TC de fonte {tc(de_t(m.get('start')), q)}")


# ---------- importar / listar ----------

def importar(a) -> None:
    doc = Path(a.fcpxml).expanduser().resolve()
    raiz = ET.parse(documento(doc)).getroot()
    lib = raiz.find("library")
    if lib is None and not a.sem_biblioteca:
        sys.exit("⛔ Este FCPXML não diz em que biblioteca entrar: o Final Cut usaria a que estiver aberta "
                 "(pode ser um trabalho de verdade). Gere com `gerar`, ou use --sem-biblioteca sabendo disso.")
    subprocess.run(["open", "-b", BUNDLE_ID, str(doc)], check=True)
    print(f"Mandei o Final Cut abrir {doc.name}"
          + (f" → {urllib.parse.unquote(lib.get('location'))}" if lib is not None else ""))
    print("Confira com: fcp.py listar")


SCRIPT_LISTAR = f'''
set saida to ""
tell application id "{BUNDLE_ID}"
    repeat with b in libraries
        set saida to saida & "biblioteca: " & (name of b) & linefeed
        repeat with e in events of b
            set saida to saida & "  evento: " & (name of e) & linefeed
            repeat with p in projects of e
                set saida to saida & "    projeto: " & (name of p) & linefeed
            end repeat
        end repeat
    end repeat
end tell
return saida
'''


def listar(a) -> None:
    r = subprocess.run(["osascript", "-e", SCRIPT_LISTAR], capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit("AppleScript falhou (o Final Cut está aberto? o Terminal/Claude tem permissão em "
                 "Ajustes › Privacidade › Automação?):\n" + r.stderr.strip())
    print(r.stdout.rstrip() or "(nenhuma biblioteca aberta)")


def main(argv=None) -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    g = sub.add_parser("gerar")
    g.add_argument("--saida", required=True)
    g.add_argument("--biblioteca", required=True, help="biblioteca NOVA de teste, .fcpbundle")
    g.add_argument("--evento", default="KIT TESTE")
    g.add_argument("--projeto", default="KIT TESTE")
    g.add_argument("--tc-inicio", default="01:00:00:00")
    g.add_argument("--versao", default=VERSAO_PADRAO)
    g.add_argument("--corte", action="append", required=True, help="arquivo#entrada#duracao (quadros)")
    g.add_argument("--marcador", action="append", help="quadro_da_timeline:texto")
    g.set_defaults(f=gerar)
    for nome, f in (("validar", validar), ("ler", ler)):
        s = sub.add_parser(nome)
        s.add_argument("fcpxml")
        s.set_defaults(f=f)
    i = sub.add_parser("importar")
    i.add_argument("fcpxml")
    i.add_argument("--sem-biblioteca", action="store_true")
    i.set_defaults(f=importar)
    sub.add_parser("listar").set_defaults(f=listar)
    a = p.parse_args(argv)
    a.f(a)


if __name__ == "__main__":
    main()
