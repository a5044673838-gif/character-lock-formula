# character-lock-formula
[![u-jackxyz72-lock-the-character-lock-the-look-5384e976](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/a5044673838-gif/character-lock-formula/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/a5044673838-gif/character-lock-formula/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)

A reusable AI-video formula (987 characters) that keeps one original animated character recognizable — same face, outfit, palette and voice — across every scene, shot, expression and pose, with a shot-prompt template, continuity rules, locked voice/lip-sync levels, QC/export settings and drift fixes.

```text
CHARACTER LOCK: same face+voice every shot.
1 ANCHORS verbatim: PIP,9,round freckled face,amber eyes,teal bob,red bow,hoodie#E8A812,shorts#1E2A4A,sneakers,4-heads,brass key. Sheet:front/side/back/3-4,6 faces,white bg,one seed;best=REF1-4,never redesign.
2 PROMPT: [PIP-LOCK+REF]+action+place+camera(WS/MS/CU,lens,move)+light(time,dir)+same style tag. Neg:new face,hair/outfit change,extra fingers,blur,text.
3 CONTINUITY: fixed seed/scene;char-ref wt .8-1;same LoRA/adapter+strength if any;lock wardrobe/prop/palette/bg;last frame N=first-frame ref N+1;cut on action,match eyeline/dir.
4 VOICE: locked clone/profile,pitch/speed fixed;lines in one session,<=12 words/shot,.3s pauses;lip-sync to final audio,mouth in CU/MS;music-18dB,ambience-24dB,SFX-12dB under voice.
5 QC: reject drift,regen seed+1;upscale2x,interpolate24/30fps,deflicker;export1920x1080/1080x1920 H.264,-14LUFS.
FIX drift:raise ref wt+CU ref. Outfit swap:repeat hex/wardrobe. Voice shift:reuse profile,never re-clone.
```

## Run it

```bash
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Writes `out/entry.txt` (987 characters, under the 1000-character limit).
