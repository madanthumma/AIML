from langdetect import detect

text = "Bonjour tout le monde"
language = detect(text)
print(f"The detected language is: {language}")
The detected language is: fr
from langdetect import detect_langs

text = "Bonjour, I hope you are doing well"
langs = detect_langs(text)
print(langs)

