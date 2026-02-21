# Game Info Lookup CLI

A command-line tool to look up video game information using the RAWG API.
Displays name, release date, rating, platforms, genres and average playtime.

## Requirements
- Python 3.10 or above
- requests (`pip install requests`)
- python-dotenv (`pip install python-dotenv`)

## Setup
1. Get a free API key at rawg.io/apidocs
2. Create a `.env` file in the project root:
```
RAWG_API_KEY=your_key_here
```

## How to Run
```
git clone https://github.com/apathydevil/Game-Info-Lookup-CLI
cd Game-Info-Lookup-CLI
pip install -r requirements.txt
python main.py
```

## What I Learned
My fifth project. Learned how to use API keys securely with .env files,
split code across multiple files using modules, and work with deeply
nested API responses using list comprehensions.