# AI Toolkit

A simple command-line AI application built using Hugging Face Transformers.

The toolkit includes three AI tasks:

1. Sentiment Analysis
2. Question Answering
3. Text Summarization

## Models Used

* Sentiment Analysis: `distilbert-base-uncased-finetuned-sst-2-english`
* Question Answering: `distilbert-base-cased-distilled-squad`
* Summarization: `facebook/bart-large-cnn`

## Features

* Analyze whether a sentence is positive or negative.
* Answer questions using a provided context.
* Summarize long text.
* Interactive command-line menu.
* Models are loaded once when the program starts.

## Project Structure

```text
huggingface-basics/
│
├── app.py
├── README.md
├── requirements.txt
└── .gitignore
```

## Installation

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```bash
.venv\Scripts\Activate.ps1
```

Install the required libraries:

```bash
pip install -r requirements.txt
```

## Run the Project

```bash
python app.py
```

The models will be downloaded automatically the first time the application runs.

## Example Menu

```text
============================
Welcome to AI Toolkit
============================

1. Sentiment Analysis
2. Question Answering
3. Summarization
4. Exit
```

## Technologies

* Python
* Hugging Face Transformers
* PyTorch
