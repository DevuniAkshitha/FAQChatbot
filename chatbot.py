import nltk
nltk.download('punkt')
import tkinter as tk
from tkinter import scrolledtext
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
faq = {
    "What is Artificial Intelligence?":
        "Artificial Intelligence is the simulation of human intelligence by machines.",

    "What is Python?":
        "Python is a simple and powerful programming language.",

    "What is Machine Learning?":
        "Machine Learning is a branch of AI where computers learn from data.",

    "Who developed Python?":
        "Python was developed by Guido van Rossum.",

    "What is CodeAlpha?":
        "CodeAlpha provides internship opportunities and real-world projects."
}
questions = list(faq.keys())
def chatbot():
    user_question = entry.get()
    all_text = questions + [user_question]
    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform(all_text)
    similarity = cosine_similarity(vectors[-1], vectors[:-1])
    index = similarity.argmax()
    answer = faq[questions[index]]
    output.delete(1.0, tk.END)
    output.insert(tk.END, "You: " + user_question + "\n\n")
    output.insert(tk.END, "Bot: " + answer)
window = tk.Tk()
window.title("FAQ Chatbot")
window.geometry("600x450")
title = tk.Label(window,
                 text="FAQ Chatbot",
                 font=("Arial",16,"bold"))
title.pack(pady=10)
label = tk.Label(window,
                 text="Ask a Question")
label.pack()
entry = tk.Entry(window,
                 width=60)
entry.pack(pady=5)
button = tk.Button(window,
                   text="Ask",
                   command=chatbot)
button.pack()
output = scrolledtext.ScrolledText(window,
                                   width=70,
                                   height=15)
output.pack(pady=10)
window.mainloop()