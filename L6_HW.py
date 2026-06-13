import os
import speech_recognition as sr
from deep_translator import GoogleTranslator
from gtts import gTTS
import playsound

languages = {
    "1": ("English","en"),
    "2": ("Hindi","hi"),
    "3": ("Tamil","ta"),
    "4": ("Telugu","te"),
    "5": ("Bengali","bn"),
    "6": ("Marathi","mr"),
    "7": ("Gujarati","gu"),
    "8": ("Malayalam","ml"),
    "9": ("Punjabi","pa"),
    "10": ("Spanish","es"),
    "11": ("French","fr")
}

def speak(text, language):
    try:
        tts = gTTS(text=text, lang=language, slow=False)
        file = "temp_voice.mp3"
        tts.save(file)
        playsound.playsound(file)
        os.remove(file)
    except Exception as e:
        print(f"❌ Audio Error: {e}")

def speech_to_text(source_language="auto"):
    recognizer = sr.Recognizer()
    while True:
        try:
            with sr.Microphone() as source:
                print("\n🎤 Speak now...")
                recognizer.adjust_for_ambient_noise(source, duration=1)
                audio = recognizer.listen(source)
            print("🔄 Recognizing...")
            if source_language == "auto":
                text = recognizer.recognize_google(audio)
            else:
                text = recognizer.recognize_google(audio, language=source_language)
            print(f"✅ You said: {text}")
            return text
        except sr.UnknownValueError:
            print("❌ Could not understand. Try again.")
        except sr.RequestError as e:
            print(f"❌ Speech API Error: {e}")
            return ""

def translate_text(text, source, target):
    try:
        result = GoogleTranslator(
            source=source,
            target=target
        ).translate(text)

        print(f"✨ Translation: {result}")
        return result

    except Exception as e:
        print(f"❌ Translation Error: {e}")
        return ""

def select_language(message, auto=False):
    print("\n🌐 Languages:")
    for key, value in languages.items():
        print(f"{key}. {value[0]}")

    if auto:
        print("0. Automatic Detection")

    choice = input(message)

    if auto and choice == "0":
        return "auto"

    return languages.get(choice, ("English","en"))[1]

def save_translation(original, translated):
    choice = input("\n💾 Save translation? (y/n): ")

    if choice.lower() == "y":
        with open("translation.txt","w",encoding="utf-8") as f:
            f.write(f"Original:\n{original}\n\nTranslation:\n{translated}")

        print("✅ Saved as translation.txt")

def main():
    source = select_language(
        "Select source language (0 for auto): ",
        True
    )
    target = select_language(
        "Select target language: "
    )
    text = speech_to_text(source)
    if text:
        translated = translate_text(
            text,
            source,
            target
        )
        if translated:
            speak(translated,target)
            save_translation(text,translated)
            print("✅ Completed!")

if __name__ == "__main__":
    main()