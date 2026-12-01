# AutoGen HR Assistant

A simple AI agent application built using AutoGen and OpenAI GPT-4.1-mini to generate professional, domain-specific job descriptions.

## Features

- HR Assistant: Generates job descriptions for Junior Python Developers.
- Lawyer Assistant: Generates job descriptions for Junior Lawyers.
- Structured output with job title, experience and five bullet points.
- Role-based and domain-specific prompting.
- Asynchronous execution, error handling and resource cleanup.
- Secure API key management using environment variables.

## Technologies Used

- Python 3.11
- AutoGen
- OpenAI GPT-4.1-mini
- Asyncio
- Python-dotenv

## Setup and Execution

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```ini
OPENAI_API_KEY=your_api_key
OPENAI_MODEL=gpt-4.1-mini
```

Run the HR Assistant:

```bash
python hr_agent.py
```

Run the Lawyer Assistant:

```bash
python lawyer_agent.py
```

## Learning Outcomes

- Building AI agents using AutoGen.
- Understanding system prompts and task prompts.
- Applying structured and domain-specific prompt engineering.
- Understanding asynchronous programming and model client management.

