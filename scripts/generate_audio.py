#!/usr/bin/env python3
"""Generate a batch of Mandarin lesson clips with one OmniVoice model load."""

import argparse
import json
from pathlib import Path

import soundfile as sf
from omnivoice import OmniVoice


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path, help="JSON file containing a clips array")
    parser.add_argument("--model", default="k2-fsa/OmniVoice")
    parser.add_argument("--device", default="mps", help="Use mps on Apple Silicon")
    args = parser.parse_args()

    manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    clips = manifest["clips"]
    if not clips:
        raise SystemExit("The manifest has no clips")

    model = OmniVoice.from_pretrained(args.model, device_map=args.device)
    for clip in clips:
        output = Path(clip["output"])
        output.parent.mkdir(parents=True, exist_ok=True)
        samples = model.generate(text=clip["text"], language="Chinese")[0]
        sf.write(output, samples, 24000)
        print(f"Wrote {output}")


if __name__ == "__main__":
    main()
