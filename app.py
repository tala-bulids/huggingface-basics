from transformers import (
    pipeline,
    AutoTokenizer,
    AutoModelForQuestionAnswering,
    AutoModelForSeq2SeqLM,
)

# Load everything ONCE
sentiment_pipeline = pipeline(
    "sentiment-analysis",
    model="distilbert-base-uncased-finetuned-sst-2-english"
)

qa_model_name = "distilbert-base-cased-distilled-squad"

qa_tokenizer = AutoTokenizer.from_pretrained(qa_model_name)
qa_model = AutoModelForQuestionAnswering.from_pretrained(qa_model_name)

qa_pipeline = pipeline(
    "question-answering",
    model=qa_model,
    tokenizer=qa_tokenizer
)

summarization_model_name = "facebook/bart-large-cnn"

summarization_tokenizer = AutoTokenizer.from_pretrained(
    summarization_model_name
)

summarization_model = AutoModelForSeq2SeqLM.from_pretrained(
    summarization_model_name
)

summarization_pipeline = pipeline(
    "summarization",
    model=summarization_model,
    tokenizer=summarization_tokenizer
)

# Functions
def sentiment_analysis():
    sentence = input("Enter the text to analyze sentiment: ")
    result = sentiment_pipeline(sentence)
    print("\nResult:")
    print(result)


def question_answering():
    question = input("Enter your question: ")
    context = input("Enter the context: ")
    result = qa_pipeline(
        question=question,
        context=context
    )
    print("\nResult:")
    print(result)


def summarization():
    text = input("Enter the text to summarize: ")
    result = summarization_pipeline(
        text,
        max_length=60,
        min_length=10,
        do_sample=False
    )
    print("\nResult:")
    print(result)


def main():
    while True:

        choice = input("""
============================
Welcome to AI Toolkit
============================

1. Sentiment Analysis
2. Question Answering
3. Summarization
4. Exit

Choose:
""")

        if choice == "1":
            sentiment_analysis()

        elif choice == "2":
            question_answering()

        elif choice == "3":
            summarization()

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()