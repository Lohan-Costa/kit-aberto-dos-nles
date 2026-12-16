"""Copia um AAF do Resolve e põe o NOME DO CLIPE na mob de fita (reel/tape) que o Resolve deixa em branco. Não altera o original.

Medido: no AAF do preset `AVID AAF` (com "Use unique filenames" desmarcado) a mob de fita sai com nome vazio; o que se quer é que ela se chame
igual ao clipe (`<clipe>`). A propriedade "Reel Name" não é gravável pela API do Resolve 21.1.

Para cada master: segue master -> mob de arquivo (nome do clipe) -> mob de fita (nome vazio) e grava o nome do clipe na fita.
Só preenche fita VAZIA; recusa sobrescrever a saída; confere no fim que nada mais mudou (mesmos mobs, mesmos ids).

    python3 aaf_nome_de_fita.py <entrada.aaf> <saida.aaf>
"""
from __future__ import annotations

import shutil
import sys
from pathlib import Path

import aaf2


def main() -> int:
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    ent, sai = Path(sys.argv[1]), Path(sys.argv[2])
    if not ent.is_file():
        print(f"✋ não achei {ent}", file=sys.stderr)
        return 1
    if sai.exists():
        print(f"✋ {sai} já existe: escolha outro nome (não sobrescrevo).", file=sys.stderr)
        return 1
    shutil.copyfile(ent, sai)
    mudou = vazias = 0
    with aaf2.open(str(sai), "r+") as f:
        antes = {str(m.mob_id): (type(m).__name__, m.name or "") for m in f.content.mobs}
        for master in [m for m in f.content.mobs if type(m).__name__ == "MasterMob"]:
            nome = master.name or ""
            if not nome:
                continue
            for slot in master.slots:
                alvo_id = getattr(slot.segment, "mob_id", None)
                if alvo_id is None:
                    continue
                arquivo = f.content.mobs.get(alvo_id)
                if arquivo is None:
                    continue
                for s2 in arquivo.slots:
                    fita_id = getattr(s2.segment, "mob_id", None)
                    if fita_id is None:
                        continue
                    fita = f.content.mobs.get(fita_id)
                    if fita is None or type(fita).__name__ != "SourceMob":
                        continue
                    if not (fita.name or ""):
                        fita.name = nome
                        mudou += 1
        depois = {str(m.mob_id): (type(m).__name__, m.name or "") for m in f.content.mobs}
    estrutura_igual = set(antes) == set(depois) and all(antes[k][0] == depois[k][0] for k in antes)
    mudados = [k for k in antes if antes[k][1] != depois[k][1]]
    print(f"fitas preenchidas: {mudou} | mobs: {len(antes)} -> {len(depois)} | mesma estrutura e ids: {estrutura_igual} | nomes alterados: {len(mudados)}")
    return 0 if estrutura_igual and len(mudados) == mudou else 1


if __name__ == "__main__":
    sys.exit(main())
