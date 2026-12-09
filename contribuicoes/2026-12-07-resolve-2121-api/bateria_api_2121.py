"""Bateria curta da API do DaVinci Resolve Studio 21.2.1 com mídia sintética.

Uso (Resolve Studio aberto, "External scripting" liberado, ffmpeg no PATH):
    python3 bateria_api_2121.py <pasta de trabalho vazia>

O que faz: gera um ProRes 720p25 de 10 s (TC 01:00:00:00, tom de 1 kHz); troca para o banco LOCAL pela API nova
(`SetCurrentProjectLibrary`); cria projetos `LAB_API_2121_*_<data_hora>` lá; mede cada item do changelog do 21.2.1; e VOLTA ao
banco que estava aberto. Não toca em projeto nenhum fora desses. Imprime uma linha JSON por passo.
"""
import json, os, subprocess, sys, time

RODADA = time.strftime("%Y%m%d_%H%M%S")  # cada rodada cria projetos novos

MODS = "/Library/Application Support/Blackmagic Design/DaVinci Resolve/Developer/Scripting/Modules"
if sys.platform == "darwin":
    os.environ.setdefault("RESOLVE_SCRIPT_API", os.path.dirname(MODS))
    os.environ.setdefault("RESOLVE_SCRIPT_LIB", "/Applications/DaVinci Resolve/DaVinci Resolve.app/Contents/Libraries/Fusion/fusionscript.so")
    sys.path.append(MODS)
import DaVinciResolveScript as drs  # noqa: E402  (vem com o Resolve)


def passo(nome, f):
    try:
        v = f()
    except Exception as e:  # a bateria registra e segue
        v = f"EXCEÇÃO {type(e).__name__}: {e}"
    print(json.dumps({"passo": nome, "resultado": v}, ensure_ascii=False, default=repr), flush=True)
    return v


def main(trab):
    os.makedirs(trab, exist_ok=True)
    mov = os.path.join(trab, "sint_720p25.mov")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc2=size=1280x720:rate=25", "-f", "lavfi",
                    "-i", "sine=frequency=1000:sample_rate=48000", "-t", "10", "-c:v", "prores_ks", "-profile:v", "2",
                    "-c:a", "pcm_s24le", "-timecode", "01:00:00:00", mov], check=True)
    r = drs.scriptapp("Resolve")
    if not r:
        raise SystemExit("não conectou ao Resolve")
    pm = r.GetProjectManager()
    passo("versao", r.GetVersionString)
    original = passo("lib_atual_NOVA", pm.GetCurrentProjectLibrary)
    lista = passo("lib_lista_NOVA", pm.GetProjectLibraryList)
    passo("db_atual_ANTIGA", pm.GetCurrentDatabase)
    local = next(x for x in lista if x.get("ProjectLibraryType") == "Local")
    try:
        passo("troca_para_Local", lambda: pm.SetCurrentProjectLibrary(local))
        bateria(r, pm, trab, mov)
    finally:
        pm.CloseProject(pm.GetCurrentProject())
        passo("volta_ao_original", lambda: pm.SetCurrentProjectLibrary(original))
        passo("lib_final", pm.GetCurrentProjectLibrary)


def bateria(r, pm, trab, mov):
    p = pm.CreateProject(f"LAB_API_2121_A_{RODADA}")
    for k, v in [("timelineFrameRate", "25"), ("timelineResolutionWidth", "1280"), ("timelineResolutionHeight", "720")]:
        p.SetSetting(k, v)
    mp = p.GetMediaPool()
    pasta = mp.AddSubFolder(mp.GetRootFolder(), "PASTA_ORIG")
    passo("Folder.SetName", lambda: [pasta.SetName("PASTA_RENOMEADA"), pasta.GetName()])
    mp.SetCurrentFolder(pasta)
    c = mp.ImportMedia([mov])[0]
    passo("GetClipProperty chaves (sem / com skipEmpty)",
          lambda: [len(c.GetClipProperty()), len(c.GetClipProperty(None, {"skipEmpty": True}))])
    tl = mp.CreateTimelineFromClips("TL_A", [c])
    p.SetCurrentTimeline(tl)
    v = tl.GetItemListInTrack("video", 1)[0]
    ini, fim = v.GetStart(), v.GetEnd()
    passo("clipe SetStart(+25) / SetEnd(-25)", lambda: [v.SetStart(ini + 25), v.SetEnd(fim - 25)])
    passo("clipe start/end/left/right", lambda: [v.GetStart(), v.GetEnd(), v.GetLeftOffset(), v.GetRightOffset()])
    passo("audio ligado acompanhou", lambda: [[x.GetStart(), x.GetEnd()] for x in tl.GetItemListInTrack("audio", 1)])
    tl.SetCurrentTimecode("01:00:12:00")
    tl.InsertGeneratorIntoTimeline("10 Step")
    G = [x for x in tl.GetItemListInTrack("video", 1) if x.GetName() == "10 Step"][0]
    passo("gerador Get/SetLeftOffset, SetRightOffset", lambda: [G.GetLeftOffset(), G.SetLeftOffset(10), G.SetRightOffset(10)])
    gs, ge = G.GetStart(), G.GetEnd()
    passo("gerador SetEnd(+50) / SetStart(+10)", lambda: [G.SetEnd(ge + 50), G.SetStart(gs + 10), G.GetStart(), G.GetEnd()])
    tl.CreateCompoundClip([tl.GetItemListInTrack("video", 1)[0]], {"name": "COMP"})
    comp = [x for x in tl.GetItemListInTrack("video", 1) if x.GetName() == "COMP"][0]
    passo("DecomposeInPlace", lambda: [comp.DecomposeInPlace(),
                                       [[x.GetName(), x.GetStart(), x.GetEnd()] for x in tl.GetItemListInTrack("video", 1)]])
    p.SetRenderSettings({"TargetDir": os.path.join(trab, "render"), "CustomName": "teste"})  # sem destino, o AddRenderJob não cria o job
    p.SetCurrentRenderMode(1)
    for k, val in [("RenderAtSourceResolution", True), ("DisableSizingAndBlankingOutput", True), ("FlatPass", r.FLAT_PASS_ALWAYS_ON)]:
        passo(f"SetRenderSettings {k} (Single clip)", lambda: p.SetRenderSettings({k: val}))
    p.SetCurrentRenderMode(0)
    passo("SetRenderSettings RenderAtSourceResolution (Individual clips)", lambda: p.SetRenderSettings({"RenderAtSourceResolution": True}))
    job = passo("AddRenderJob", p.AddRenderJob)
    passo("job", lambda: {k: p.GetRenderJobList()[-1].get(k) for k in
                          ("RenderMode", "RenderAtSourceResolution", "DisableSizingAndBlankingOutput", "FlatPass", "RemoteWorkstation")})
    p.DeleteRenderJob(job)
    p.SetCurrentRenderMode(1)
    passo("GetRemoteRenderingWorkstations", p.GetRemoteRenderingWorkstations)
    passo("CreateEmptyTimeline com nome repetido (sem diálogo?)", lambda: mp.CreateEmptyTimeline("TL_A"))
    drt = os.path.join(trab, "TL_A.drt")
    passo("Export DRT", lambda: tl.Export(drt, r.EXPORT_DRT, r.EXPORT_NONE))
    pm.SaveProject()
    for caso, opts in [("padrao", {}), ("True", {"setProjectSettings": True}), ("False", {"setProjectSettings": False})]:
        pm.CloseProject(pm.GetCurrentProject())
        q = pm.CreateProject(f"LAB_API_2121_B_{caso}_{RODADA}")
        chaves = ("timelineFrameRate", "timelineResolutionWidth", "timelineResolutionHeight")
        antes = {k: q.GetSetting(k) for k in chaves}
        t = q.GetMediaPool().ImportTimelineFromFile(drt, dict(opts, timelineName="TL_IMPORT"))
        passo(f"DRT 720p25 em projeto novo, setProjectSettings={caso}", lambda: {
            "projeto_antes": antes, "projeto_depois": {k: q.GetSetting(k) for k in chaves},
            "timeline": t and {k: t.GetSetting(k) for k in chaves}})
        pm.SaveProject()


if __name__ == "__main__":
    main(sys.argv[1])
