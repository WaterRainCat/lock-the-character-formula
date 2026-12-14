#!/usr/bin/env python3
"""Write the lock-the-character formula entry to entry.txt.

Output directory is $MAKEFUN_OUTPUT_DIR when set, else /output.
Atomic write (temp file + rename), mode 0644, stdlib only.
Gate: 1-1000 characters.
"""

import os
import tempfile

TEXT = (
    "1) LOCK: Sheet (front/side/back, 6 expressions, poses) for your original "
    "hero; anchors verbatim every prompt: face/eyes, hair, outfit, palette hex, "
    "proportions, prop. 2) SHOT: '[anchors], [action/expression], [setting], "
    "[camera: size+move], [lighting], [style: flat 2D, clean line] --neg extra "
    "fingers, morphing face, outfit/color change, text, watermark.' "
    "3) CONTINUITY: same seed; attach sheet as reference (LoRA/adapter if "
    "supported, fixed strength); reuse wardrobe/prop/bg plates; end frame of "
    "shot N = start of N+1; match eyeline/screen direction. 4) SOUND: lock voice "
    "profile (age, timbre, accent, pace; same TTS voice+seed); dialogue first, "
    "animate to it, lip-sync visemes, lines ≤4s; low ambience, music ducked "
    "under speech, SFX on action beats. 5) FINISH: denoise, deflicker, inpaint "
    "drifting face/hands, upscale 2x, interpolate 24fps, export 1080p H.264, "
    "-14 LUFS. FIX: drift→raise reference strength/lower motion; "
    "flicker→deflicker+lock seed; bad lips→shorten/re-time line."
)


def main() -> None:
    if not 1 <= len(TEXT) <= 1000:
        raise ValueError("entry outside gate")
    output_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip() or "/output"
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    fd, tmp_path = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as tmp:
            tmp.write(TEXT + "\n")
            tmp.flush()
            os.fsync(tmp.fileno())
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, target)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
