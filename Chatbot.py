# ****** CHATBOT BILINGÜE ******

import random
import json
import pickle
import numpy as np
import nltk
import spacy  # Nuevo: Para lematización precisa en español e inglés

from keras.models import load_model

# Cargar modelos SpaCy (deben estar descargados: es_core_news_sm y en_core_web_sm)
nlp_es = spacy.load('es_core_news_sm')
nlp_en = spacy.load('en_core_web_sm')

# -----------------------------
# Cargar datos y modelo
# -----------------------------
intents = json.loads(open('intents.json', encoding="utf-8").read())
words = pickle.load(open('words.pkl', 'rb'))
classes = pickle.load(open('classes.pkl', 'rb'))
model = load_model('chatbot_model.keras')

# -----------------------------
# Funciones de preprocesamiento con SpaCy
# -----------------------------
def clean_up_sentence(sentence):
    idioma = detectar_idioma(sentence)
    nlp = nlp_en if idioma == 'en' else nlp_es
    doc = nlp(sentence.lower())
    sentence_words = [token.lemma_ for token in doc if not token.is_punct and not token.is_stop]  # Lematiza y filtra stopwords/puntuación
    return sentence_words

def bag_of_words(sentence):
    sentence_words = clean_up_sentence(sentence)
    bag = [0] * len(words)
    for w in sentence_words:
        for i, word in enumerate(words):
            if word == w:
                bag[i] = 1
    return np.array(bag)

# -----------------------------
# Predicción de clase
# -----------------------------
def predict_class(sentence):
    bow = bag_of_words(sentence)
    res = model.predict(np.array([bow]))[0]
    max_index = np.where(res == np.max(res))[0][0]
    category = classes[max_index]
    return category

# -----------------------------
# Detección simple de idioma (misma función)
# -----------------------------
def detectar_idioma(texto):
    """Detecta el idioma de forma sencilla por palabras clave comunes."""
    palabras_ingles = {"the", "is", "are", "hello", "hi", "thanks", "please", "you"}
    tokens = set([w.lower() for w in nltk.word_tokenize(texto)])
    if tokens & palabras_ingles:  # Si hay intersección, es inglés
        return "en"
    return "es"

# -----------------------------
# Obtener respuesta en idioma correcto
# -----------------------------
def get_response(tag, intents_json, idioma="es"):
    list_of_intents = intents_json['intents']
    for i in list_of_intents:
        if i["tag"] == tag:
            # Si el intent tiene respuestas bilingües
            if idioma == "en" and "responses_en" in i:
                return random.choice(i["responses_en"])
            elif idioma == "es" and "responses_es" in i:
                return random.choice(i["responses_es"])
            # Compatibilidad con intents antiguos
            elif "responses" in i:
                return random.choice(i["responses"])
    return "Lo siento, no encontré una respuesta adecuada. / Sorry, I couldn’t find an answer."

# -----------------------------
# Función principal de respuesta
# -----------------------------
def respuesta(message):
    idioma = detectar_idioma(message)
    tag = predict_class(message)
    return get_response(tag, intents, idioma)

# -----------------------------
# Ejecución del chatbot
# -----------------------------
print("🤖 ¡Hola! Soy tu asistente virtual DeAventura. Escribe 'salir' para terminar.")
while True:
    message = input("Tú: ")
    if message.lower() == 'salir':
        break
    if message.strip() == '':
        continue
    print("Bot:", respuesta(message))