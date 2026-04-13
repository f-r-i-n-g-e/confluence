# Confluence Project

A Python project that creates a decision tree using Confluence pages and links. The tree is defined in python and is currently an animal tree but could be anything

## Getting Started

### Setup

1. Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install runtime requirements:

```powershell
pip install -r requirements.txt
```

3. Copy the example environment file and fill in your Confluence credentials:

```powershell
copy .env.example .env
```

### Run the Project

```powershell
python main.py
```

## Environment Variables

The application requires the following variables in `.env`:

- `CONFLUENCE_URL`
- `CONFLUENCE_USERNAME`
- `CONFLUENCE_API_TOKEN`
- `CONFLUENCE_SPACE_KEY`
- `CONFLUENCE_SPACE_ID`

## Tests

Install development dependencies:

```powershell
pip install -r requirements-dev.txt
```

Run tests with:

```powershell
python -m pytest
```

## Project Structure

- `main.py` - Main entry point and page tree builder
- `animal_tree.py` - Decision tree model for animal classification
- `question.py` - Question and Answer data models
- `confluence_page.py` - Confluence wiki page content generator
- `confluence_client.py` - Confluence REST client

## AI

Create using github co-pilot for fun.
