# Local Chatbot using Ollama and Llama 3

A simple local chatbot built with Flask and Ollama using the Llama 3 model.

## Features

- Local LLM inference
- Flask backend
- REST API communication
- Llama 3 integration
- Lightweight web interface
- Privacy-focused local execution

## Tech Stack

- Python
- Flask
- Ollama
- Llama 3
- HTML

## Project Structure

```
Task-8/
│
├── bot.py
├── requirements.txt
└── README.md
```

## Installation

### Clone Repository

```bash
git clone <repo-url>
cd Local-Chatbot-Ollama-Llama3
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Start Ollama

```bash
ollama serve
```

### Pull Llama 3

```bash
ollama pull llama3
```

### Run Application

```bash
python bot.py
```

Open:

```
http://127.0.0.1:5000
```

## Architecture

User Input
↓
Flask Frontend
↓
REST API Request
↓
Ollama (Llama 3)
↓
Generated Response

## Assignment Objective

Demonstrates local deployment of a Large Language Model using Ollama and Flask while maintaining user privacy through local inference.  