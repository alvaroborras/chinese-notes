---
name: improve-lesson
description: Enrich Mandarin lesson notes, standardize them as review-ready Markdown, and add consistent vocabulary and dialogue audio.
---

# Improve lesson

Turn rough Mandarin class notes into a clear, accurate lesson that fits this repository. Preserve the learner's intended content and useful details while correcting clear errors and filling gaps needed for a coherent review note.

## Repository conventions

- Lessons live in `HSKx/lessons/lesson-NN.md`. Use lowercase filenames and two-digit lesson numbers.
- Lesson files use a top-level title, clear section headings, concise explanations, and examples. They contain theory and reference material for review, not exercises, quizzes, or answer keys.
- Explain grammar in plain English. For each important pattern, give its structure, meaning, word order, and relevant usage or pronunciation notes. Include several natural examples where they clarify the concept.
- Every vocabulary or reference table has Hanzi, Pinyin, and English columns. Fill all three for every row. Do not put HTML audio controls in tables because Quiet and Obsidian may render them incorrectly.
- Each Chinese example and each dialogue turn includes Hanzi, pinyin, and an English meaning. Dialogue turns have clear speaker labels and are separated for easy reading.
- Put audio players in their own Markdown paragraphs outside tables, close to the matching section. Use relative paths and stable descriptive filenames.

## Workflow

1. Inspect the target lesson and neighboring lessons. Preserve user edits, examples, and the original topic. If a source file uses a nonstandard name, move it to the repository's lesson filename convention without discarding its content.
2. Identify the concepts, vocabulary, source examples, and any dialogues. Correct typos or inaccurate Mandarin, and clarify ambiguous grammar carefully. Do not invent a new lesson topic.
3. Organize the material into a consistent Markdown lesson. Add useful explanations, natural examples, pinyin with tone marks, and English translations. Keep examples within the lesson's level where practical. Do not add practice sections.
4. Fill vocabulary and reference tables with Hanzi, pinyin, and English. Keep table cells plain text.
5. Generate one short audio clip per vocabulary entry with the repository's configured TTS workflow. Put each player in a standalone paragraph under a clearly named audio subsection. Reuse an existing audio file only when its spoken content and voice match exactly.
6. Add one or more natural example dialogues when they help explain the lesson. Include Hanzi, pinyin, and English for each turn. Give dialogue speakers distinct voices, alternate female and male voices where appropriate, and leave a brief pause between turns. Put the dialogue player outside tables.
7. Use `scripts/generate_audio.py` with a temporary JSON manifest for batches. Vocabulary uses the configured default Mandarin female voice. For dialogue, use explicit per-turn voice IDs from the repository's established workflow. Do not change TTS provider or voice assignments without the user's direction.
8. Add a row for every final audio file to `HSKx/media-catalog.md`. Record the file path, lesson and section, exact Hanzi spoken, language, TTS provider and version, voice, and generation date. Do not catalog temporary dialogue turn files.
9. Validate all audio paths and files, ensure the catalog matches the audio files, and check that no audio controls remain inside tables. Review the rendered Markdown when the target renderer is available.
10. Report material corrections or assumptions. Commit and push only when the user asks or has already authorized repository publication for this task.

## Current audio workflow

The repository currently uses Microsoft Edge neural TTS through `edge-tts` 7.4.2. The vocabulary voice is `zh-CN-XiaoxiaoNeural`. Dialogue voices are `zh-CN-XiaoxiaoNeural` for the female speaker and `zh-CN-YunxiNeural` for the male speaker. The batch generator is `scripts/generate_audio.py`. Catalog final MP3 files in the matching level's `media-catalog.md`.
