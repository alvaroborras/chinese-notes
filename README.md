# Chinese Notes

Mandarin review notes organized by HSK level. Each lesson presents concepts and reference material for review. Lessons contain theory, vocabulary, sections, and dialogues. They do not contain practice exercises.

## Structure

```text
HSK1/
  lessons/
    lesson-01.md
    lesson-02.md
  audio/
    lesson-01-word-01-nihao.mp3
    lesson-01-dialogue.mp3
  media-catalog.md
HSK2/
  lessons/
  audio/
  media-catalog.md
...
HSK6/
  lessons/
  audio/
  media-catalog.md
```

Lesson files use two-digit numbers so they sort consistently. Add new lessons to the appropriate level's `lessons/` directory and related audio to that level's `audio/` directory.

## Lesson format

Use one consistent Markdown structure across levels:

1. A top-level heading with the lesson number and topic.
2. Second-level headings for each major section, such as **Concept**, **Vocabulary**, **Dialogue**, or **Culture**.
3. Third-level headings for subsections where needed.
4. Short paragraphs and lists for explanations and examples.
5. Tables for compact reference material.

Every vocabulary table must have **Hanzi**, **Pinyin**, and **English** columns. Tables that present sentences or examples must include the Hanzi, pinyin, and English meaning. Format each dialogue turn with a clear speaker label and separate lines for Hanzi, pinyin, and English translation.

Keep lesson content focused on concepts and material to review. Do not add practice prompts, drills, quizzes, or answer keys.

## Audio workflow

Use Microsoft Edge neural TTS through `edge-tts` for all generated speech. Keep one selected voice for vocabulary across lessons. For dialogue, use a distinct voice per speaker and preserve speaker assignments across lessons. Update this policy and the media catalog if the model or voice assignments change.

Generate clips in a batch with `scripts/generate_audio.py`. The script requests each clip concurrently and assembles dialogue turns with pauses. On this machine, use `.venv-omnivoice/bin/python scripts/generate_audio.py manifest.json`. The environment name is historical. It contains `edge-tts` and `pydub`.

Example manifest:

```json
{
  "clips": [
    {"output": "HSK2/audio/lesson-01-word-01-nihao.mp3", "text": "你好。"},
    {
      "output": "HSK2/audio/lesson-01-dialogue.mp3",
      "pause_seconds": 1.5,
      "turns": [
        {"text": "你好！", "voice": "zh-CN-XiaoxiaoNeural"},
        {"text": "你好！", "voice": "zh-CN-YunxiNeural"}
      ]
    }
  ]
}
```

Vocabulary defaults to `zh-CN-XiaoxiaoNeural`. Dialogue entries specify a voice for each turn. The script assembles dialogue turns with the requested pause duration. Use short stable filenames such as `lesson-01-word-01-nihao.mp3` and `lesson-01-dialogue.mp3` in the matching level's `audio/` folder.

Keep vocabulary and reference tables limited to text. Place inline audio players in their own Markdown paragraphs immediately after the table or under a clearly named audio subheading. Audio controls inside table cells may not render consistently in Quiet or Obsidian. Use a relative path:

```markdown
<audio controls preload="none" style="width: 180px; min-width: 180px;" src="../audio/lesson-01-word-01-nihao.mp3"></audio>
```

For each final audio file, add a row to that level's `media-catalog.md` with its path, lesson and section, spoken content, language, model/version, voice, and generation date. Do not catalog temporary dialogue turn files. Reuse an existing file when its spoken content and voice match exactly.

Audio should speak Mandarin Hanzi only unless a lesson explicitly teaches another spoken language. Do not read English glosses in Mandarin vocabulary tracks. Keep the spoken sequence aligned with the lesson.

## Adding a lesson

1. Create `HSKx/lessons/lesson-NN.md` using the shared lesson format.
2. Check that every table or dialogue includes Hanzi, pinyin, and English.
3. Add section audio under `HSKx/audio/` using the stable naming pattern.
4. Add or update the matching row in `HSKx/media-catalog.md`.
5. Add relative audio links in the lesson next to the sections they play.
6. Review the rendered Markdown and verify each audio link points to its cataloged file.

## Existing audio status

Lessons 1 and 2 use Edge neural TTS MP3 clips. Vocabulary uses zh-CN-XiaoxiaoNeural. Lesson 2 dialogue alternates zh-CN-XiaoxiaoNeural and zh-CN-YunxiNeural with pauses. The local Python environment is machine-specific and excluded from Git.
