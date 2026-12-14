import os

ENTRY = (
    "CHARACTER LOCK: same face+voice every shot.\n"
    "1 ANCHORS verbatim: PIP,9,round freckled face,amber eyes,teal bob,red bow,hoodie#E8A812,shorts#1E2A4A,sneakers,4-heads,brass key. Sheet:front/side/back/3-4,6 faces,white bg,one seed;best=REF1-4,never redesign.\n"
    "2 PROMPT: [PIP-LOCK+REF]+action+place+camera(WS/MS/CU,lens,move)+light(time,dir)+same style tag. Neg:new face,hair/outfit change,extra fingers,blur,text.\n"
    "3 CONTINUITY: fixed seed/scene;char-ref wt .8-1;same LoRA/adapter+strength if any;lock wardrobe/prop/palette/bg;last frame N=first-frame ref N+1;cut on action,match eyeline/dir.\n"
    "4 VOICE: locked clone/profile,pitch/speed fixed;lines in one session,<=12 words/shot,.3s pauses;lip-sync to final audio,mouth in CU/MS;music-18dB,ambience-24dB,SFX-12dB under voice.\n"
    "5 QC: reject drift,regen seed+1;upscale2x,interpolate24/30fps,deflicker;export1920x1080/1080x1920 H.264,-14LUFS.\n"
    "FIX drift:raise ref wt+CU ref. Outfit swap:repeat hex/wardrobe. Voice shift:reuse profile,never re-clone.\n"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert ENTRY.isascii()
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(f"chars={len(ENTRY)} words={len(ENTRY.split())} path={path}")


if __name__ == "__main__":
    main()
