from langdetect import detect

text = "how are you"
language = detect(text)
print(f"The detected language is: {language}")

