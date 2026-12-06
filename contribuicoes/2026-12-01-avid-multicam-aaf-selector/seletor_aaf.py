# Escreve, numa sequência AAF (pyaaf2), um trecho de grupo do Avid como Selector — igual à edição nativa —
# para a troca de câmera funcionar depois do import. Lê o grupo da .avb com o pyavb.
# Uso: g = ler_grupo("<bin>.avb", "<nome do grupo>"); seq.components.append(seletor(f, "picture", g, inicio, duracao))
import avb
from aaf2.mobid import MobID

def ler_grupo(bin_avb, nome):
    with avb.open(bin_avb) as f:
        itens = {str(i.mob.mob_id): i.mob for i in f.content.items}
        grp = [m for m in itens.values() if m.name == nome and m.usage == "group"][0]
        pic = [t for t in grp.tracks if t.media_kind == "picture"][0].component      # Selector do grupo
        interno = itens[str(pic.tracks[0].component.mob_id)]                          # mob interno ("groupoofter")
        slot = {(t.media_kind, t.index): n + 1 for n, t in enumerate(interno.tracks)}  # SlotID = ordem das trilhas
        return dict(interno=str(interno.mob_id), duracao=pic.length, selecionado=pic.selected,
                    angulos=[slot[("picture", t.component.track_id)] for t in pic.tracks],
                    som={k: slot[("sound", k)] for k in range(1, 9) if ("sound", k) in slot})

def seletor(f, kind, g, inicio, duracao, canal=None):
    s = f.create.Selector(kind)
    if kind == "picture":
        cl = [f.create.SourceClip(inicio, duracao, MobID(g["interno"]), sl, kind) for sl in g["angulos"]]
        s["Selected"].value = cl[g["selecionado"]]
        s["Alternates"].value = [c for i, c in enumerate(cl) if i != g["selecionado"]]
    else:
        s["Selected"].value = f.create.SourceClip(inicio, duracao, MobID(g["interno"]), g["som"][canal], kind)
        s["Alternates"].value = []
    return s
