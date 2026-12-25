# Chinese Notes

Mandarin review notes organized by HSK level. Each lesson presents concepts and reference material for review. Lessons contain theory, vocabulary, sections, and dialogues. They do not contain practice exercises.

## Structure

```text
HSK1/
  lessons/
    lesson-01.md
    lesson-02.md
  audio/
    lesson-01-vocabulary.wav
    lesson-01-dialogue.wav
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

Use **OmniVoice** for all generated speech audio in this repository. Keep the model consistent across lessons. Do not switch TTS model without updating this policy and the catalog.

Generate a batch with `scripts/generate_audio.py`. Put all desired clips in one JSON manifest and run one command so the model loads once for the whole batch. The first run downloads and initializes the model. Later runs reuse the local Hugging Face cache. On Apple Silicon, the local environment used here is `.venv-omnivoice` and the command is `.venv-omnivoice/bin/python scripts/generate_audio.py manifest.json`. Keep the model cache between sessions.

Example manifest:

```json
{
  "clips": [
    {"output": "HSK2/audio/lesson-01-vocabulary.wav", "text": "你好。谢谢。"},
    {"output": "HSK2/audio/lesson-01-dialogue.wav", "text": "你好！你叫什么名字？"}
  ]
}
```

The script loads the model once and generates each requested output in sequence. For each lesson, create separate vocabulary and dialogue audio when those sections exist. Use descriptive, stable filenames:

- `lesson-01-vocabulary.wav`
- `lesson-01-dialogue.wav`

Place audio in the matching level's `audio/` folder. Embed it next to the corresponding section with a relative link:

```markdown
[▶ Listen to vocabulary](../audio/lesson-01-vocabulary.wav)
```

For each audio file, add a row to that level's `media-catalog.md` recording its path, lesson and section, spoken content, language, TTS model/version, generation date, and any generation settings needed to reproduce it. Keep the catalog text-specific enough to identify and reuse an existing clip rather than generating a duplicate. If a clip is regenerated, update the existing row and replace the old file at the same path.

Audio should speak Mandarin Hanzi only unless a lesson explicitly teaches another spoken language. Do not read the English glosses as part of Mandarin vocabulary tracks. Keep the spoken sequence aligned with the lesson's displayed order.

## Adding a lesson

1. Create `HSKx/lessons/lesson-NN.md` using the shared lesson format.
2. Check that every table or dialogue includes Hanzi, pinyin, and English.
3. Add section audio under `HSKx/audio/` using the stable naming pattern.
4. Add or update the matching row in `HSKx/media-catalog.md`.
5. Add relative audio links in the lesson next to the sections they play.
6. Review the rendered Markdown and verify each audio link points to its cataloged file.

## Existing audio status

Lessons 1 and 2 currently have vocabulary audio, Lesson 2 has dialogue audio, and its country-name section has a separate track. The local OmniVoice environment and model cache are machine-specific and excluded from Git.
