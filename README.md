# AI Interview Agent

## Overview
This project is an AI-powered Interview Agent built using Python and the Groq API.

It generates role-specific interview questions, accepts candidate answers, evaluates them using an LLM, and produces an interview report.

## Features
- Generates 5 interview questions
- Supports any job role
- Evaluates every answer
- Gives scores and feedback
- Provides strengths and weaknesses
- Saves the interview transcript automatically

## Technologies
- Python
- Groq API
- python-dotenv

## Installation

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```
GROQ_API_KEY=your_api_key
```

Run:

```bash
python app.py
```

## Sample Output

- Interview Questions
- Candidate Answers
- Evaluation
- Transcript

## Future Improvements

- Voice interview support
- GUI using Streamlit
- Database integration
- PDF report generation