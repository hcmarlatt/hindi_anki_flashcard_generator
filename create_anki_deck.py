import genanki
import csv
import random

# Prompt for deck name
deck_name = input("Enter deck name: ").strip()

# Create deck with random ID
deck_id = random.randrange(1 << 30, 1 << 31)
my_deck = genanki.Deck(deck_id, deck_name)

# Define note model (card template)
my_model = genanki.Model(
    random.randrange(1 << 30, 1 << 31),
    'Hindi Flashcard Model',
    fields=[
        {'name': 'Word'},
        {'name': 'Sentence'},
        {'name': 'Translation'},
        {'name': 'Audio'},
    ],
    templates=[
        {
            'name': 'Card 1',
            'qfmt': '{{Word}}<br><br>{{Sentence}}<br><br>{{Audio}}',
            'afmt': '{{FrontSide}}<hr id="answer">{{Translation}}',
        },
    ])

# Read CSV and create notes
media_files = []
with open('output.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        audio_file = row['AudioFile']
        audio_tag = f'[sound:{audio_file.split("/")[-1]}]'

        note = genanki.Note(
            model=my_model,
            fields=[row['Word'], row['Sentence'], row['Translation'], audio_tag]
        )
        my_deck.add_note(note)
        media_files.append(audio_file)

# Generate package
package = genanki.Package(my_deck)
package.media_files = media_files

output_file = f'{deck_name.replace(" ", "_")}.apkg'
package.write_to_file(output_file)

print(f"✅ Deck created: {output_file}")
