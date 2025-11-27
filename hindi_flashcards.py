import openai
import os
import time
import csv
import requests

# Load API key from environment variable
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise ValueError("OPENAI_API_KEY not found in environment variables.")
openai.api_key = api_key

# Prompt user for word list file
file_path = input("Enter the path to your word list file: ").strip()
with open(file_path, "r", encoding="utf-8") as f:
    words = [line.strip() for line in f if line.strip()]

# Create output directory
os.makedirs("audio", exist_ok=True)

# Create CSV to track outputs
csv_path = "output.csv"
with open(csv_path, "w", encoding="utf-8", newline="") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(["Word", "Sentence", "Translation", "AudioFile"])

# Main loop
for index, word in enumerate(words, start=1):
    print(f"\n📘 Processing: {word}")

    # ---- Step 1: Get sentence + translation ----
    text_prompt = f"""\
Give me the following for the Hindi word "{word}":
1. One natural, colloquial example sentence in Hindi using the word
2. English translation of the sentence

Only return those two lines in order, nothing else.
"""
    try:
        chat_resp = openai.chat.completions.create(
            model="gpt-4o",
            messages=[{"role": "user", "content": text_prompt}],
            temperature=0.3,
        )
        content = chat_resp.choices[0].message.content.strip().splitlines()
        sentence, translation = [line.strip() for line in content]
    except Exception as e:
        print(f"❌ GPT error on word '{word}': {e}")
        continue

    # ---- Step 2: Generate audio ----
    try:
        audio_resp = openai.audio.speech.create(
            model="tts-1",
            voice="shimmer",
            input=sentence
        )
        audio_file = f"audio/{index:03d}_{word}.mp3"
        with open(audio_file, "wb") as f:
            f.write(audio_resp.content)
    except Exception as e:
        print(f"❌ Audio error on word '{word}': {e}")
        audio_file = ""

    # ---- Step 3: Write to CSV ----
    with open(csv_path, "a", encoding="utf-8", newline="") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow([word, sentence, translation, audio_file])

    print(f"✅ Done: {word}")
    time.sleep(1)
