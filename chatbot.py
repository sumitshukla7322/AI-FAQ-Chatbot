import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from preprocess import preprocess

faq = pd.read_csv("faq.csv")

questions = faq["Question"].apply(preprocess)

vectorizer = TfidfVectorizer()

question_vectors = vectorizer.fit_transform(questions)

def get_response(user_input):

    processed = preprocess(user_input)

    user_vector = vectorizer.transform([processed])

    similarity = cosine_similarity(
        user_vector,
        question_vectors
    )

    index = similarity.argmax()

    score = similarity[0][index]

    if score < 0.25:
        return "Sorry! I couldn't find an answer."

    return faq.iloc[index]["Answer"]
