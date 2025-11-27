# Hindi Anki Flashcard Generator

Automatically generates Anki flashcards for Hindi vocabulary with example sentences, translations, and audio pronunciation.

## Features

- Generates natural, colloquial Hindi example sentences for vocabulary words
- Creates English translations
- Generates audio pronunciation using OpenAI's text-to-speech
- Packages everything into importable Anki decks (.apkg files)
- Audio plays automatically on flashcards

## Requirements

- Python 3.x
- OpenAI API key
- Anki (for importing decks)

## Installation

1. Clone the repository:
```bash
git clone https://github.com/hcmarlatt/hindi-anki-flashcard-generator.git
cd hindi-anki-flashcard-generator
```

2. Create a virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install openai requests genanki
```

4. Set your OpenAI API key:
```bash
export OPENAI_API_KEY="your-api-key-here"
```

## Usage

### Step 1: Generate Flashcard Content

1. Create a text file with Hindi words (one per line):
```
नमस्ते
धन्यवाद
पानी
```

2. Run the generator:
```bash
python3 hindi_flashcards.py
```

3. Enter the path to your word list when prompted

The script will generate:
- `output.csv` with all flashcard data
- `audio/` folder with pronunciation files

### Step 2: Create Anki Deck

Run the deck packager:
```bash
python3 create_anki_deck.py
```

Enter a name for your deck when prompted. This creates an `.apkg` file you can import directly into Anki.

### Step 3: Import to Anki

1. Open Anki
2. File → Import
3. Select the generated `.apkg` file
4. Sync to AnkiWeb to access on mobile devices

## Flashcard Format

**Front:** Hindi word + Example sentence + Audio
**Back:** English translation

## Cost Estimate

Using OpenAI's API:
- GPT-4: ~$0.01 per word (sentence generation)
- TTS: ~$0.015 per 1K characters (audio)
- Approximate total: $0.02-0.03 per flashcard

## License

MIT

## Author

Hayden Marlatt
