# Burmese Stories

A synthetic dataset of **15,412 multi-turn Burmese roleplay conversations** spanning 17 genres and 16 tones. Each story contains structured dialogue, actions, and inner thoughts written in colloquial Burmese.

## Dataset Summary

| Metric | Value |
|---|---|
| Total stories | 15,412 |
| Total conversation turns | 157,018 |
| Total Burmese syllables | 18,475,202 |
| Total Myanmar script characters | 52,208,819 |
| Unique character names | 5,472 |
| Avg turns per story | 10.2 |
| Avg characters per story | 2.2 |
| Bilingual titles (Burmese + English) | 52.4% |
| Storage size | 180.3 MB |
| Files | 31 JSONL |

### Average Text Length per Turn

| Field | Characters | Myanmar Chars | Syllables |
|---|---|---|---|
| Dialogue | 102.5 | 91.6 | 34.0 |
| Action | 151.6 | 140.0 | 46.0 |
| Thought | 110.8 | 100.9 | 37.6 |

## Data Schema

The output is a **JSONL** file (`conversation.jsonl`). Each line is a valid JSON object with the following structure:

```json
{
  "scenario_title": "String - The creative title of the adapted story",
  "setting": "String - Atmospheric description of the location in Burmese/English",
  "characters": ["String", "String"],
  "roleplay_log": [
    {
      "role": "Character Name",
      "action": "Physical actions and body language (Burmese)",
      "thought": "Internal monologue and feelings (Burmese)",
      "dialogue": "Spoken dialogue (Colloquial Burmese)"
    }
  ]
}
```

## Loading the Dataset

```python
import json
from pathlib import Path

stories = []
for f in sorted(Path(".").glob("conversations*.jsonl")):
    for line in open(f, encoding="utf-8"):
        line = line.strip()
        if line:
            stories.append(json.loads(line))

print(f"Loaded {len(stories)} stories")
```

## Generation Pipeline

Stories were generated using **Google Gemini 3 Flash** (`gemini-3-flash-preview`) via `synthesis.py`.

**Process:**
1. Loads seed scenarios from [`iamketan25/roleplay-instructions-dataset`](https://huggingface.co/datasets/iamketan25/roleplay-instructions-dataset)
2. Randomly assigns a genre and tone to each scenario
3. Prompts the model to creatively adapt the scenario into a structured Burmese roleplay
4. Outputs structured JSON with setting, characters, and multi-turn dialogue

**Genres** include Romantic Comedy, Tragic Romance, Murder Mystery, Psychological Horror, Survival, Satire, and more (17 total).

**Tones** range from Wholesome & Sweet to Aggressive & Tense, Philosophical & Deep, Secretive & Whispering, and more (16 total).

### Running the Generator

```bash
pip install google-genai datasets
```

Set your API key in `synthesis.py` and run:

```bash
python synthesis.py
```

## Viewer

A browser-based viewer (`viewer.html`) is included for browsing stories interactively.

1. Open `viewer.html` in a browser
2. Load any `conversations*.jsonl` file
3. Navigate stories with arrow controls

![Viewer Screenshot](viewer_screenshot.png)

## Disclaimer

### Fictional Content

All scenarios, characters, names, places, and events are **purely fictional**. Any resemblance to actual persons or events is coincidental.

### Name Repetition

Certain Burmese names (e.g., မင်းခန့်, မေ, မင်းထက်) appear frequently across unrelated stories. This is an artifact of the model favoring statistically common names from its training data. Each story is an isolated scenario — recurring names do not imply a shared narrative.

## License & Attribution

- **Source Model:** Google Gemini 3 Flash
- **License:** CC BY 4.0
- **Seed Data:** [iamketan25/roleplay-instructions-dataset](https://huggingface.co/datasets/iamketan25/roleplay-instructions-dataset)

Generated data is subject to [Google's Generative AI Terms of Service](https://ai.google.dev/gemini-api/terms). Please credit Google Gemini when publishing or using this dataset.

## Citation

```bibtex
@misc{burmese-stories-2025,
  title={Burmese Stories: Synthetic Multi-Turn Burmese Roleplay Dataset},
  author={Lin Myat Ko},
  year={2025},
  url={https://github.com/L16H7/burmese-stories}
}
```
