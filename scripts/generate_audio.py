#!/usr/bin/env python3
"""Generate and assemble Mandarin lesson audio with Edge neural voices."""

import argparse
import asyncio
import json
from pathlib import Path

import edge_tts
from pydub import AudioSegment

FEMALE_VOICE = "zh-CN-XiaoxiaoNeural"


async def synthesize(text, voice, output):
    await edge_tts.Communicate(text, voice).save(str(output))


async def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path, help="JSON file containing a clips array")
    args = parser.parse_args()
    manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    jobs = []
    clips = manifest.get("clips", [])

    for clip in clips:
        output = Path(clip["output"])
        output.parent.mkdir(parents=True, exist_ok=True)
        if "turns" in clip:
            turn_files = []
            for index, turn in enumerate(clip["turns"]):
                temporary = output.with_name(f"{output.stem}-turn-{index + 1:02}.mp3")
                turn_files.append((temporary, turn))
                jobs.append(synthesize(turn["text"], turn["voice"], temporary))
            clip["_turn_files"] = turn_files
        else:
            jobs.append(synthesize(clip["text"], clip.get("voice", FEMALE_VOICE), output))

    if not jobs:
        raise SystemExit("The manifest has no clips")
    await asyncio.gather(*jobs)

    for clip in clips:
        if "_turn_files" not in clip:
            continue
        output = Path(clip["output"])
        assembled = AudioSegment.empty()
        pause_ms = round(clip.get("pause_seconds", 1.5) * 1000)
        for index, (turn_file, _) in enumerate(clip["_turn_files"]):
            assembled += AudioSegment.from_mp3(turn_file)
            turn_file.unlink()
            if index < len(clip["_turn_files"]) - 1:
                assembled += AudioSegment.silent(duration=pause_ms)
        assembled.export(output, format="mp3")
        print(f"Wrote {output}")

    for clip in clips:
        if "turns" not in clip:
            print(f"Wrote {clip['output']}")


if __name__ == "__main__":
    asyncio.run(main())
