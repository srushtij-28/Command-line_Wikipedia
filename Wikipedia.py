import wikipedia

def ask_wikipedia(question):
    wikipedia.set_lang("en")
    results = wikipedia.search(question)
    if results:
        summary = wikipedia.summary(results[0], sentences=3)
        return summary
    else:
        return "Sorry, I couldn't find an answer."

def main():
    while True:
        question = input("You: ")
        if question.lower() in ["exit", "quit"]:
            break
        print("AI:", ask_wikipedia(question))

if __name__ == "__main__":
    main()