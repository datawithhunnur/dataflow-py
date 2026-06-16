# dataflow-py — Video 1: Ingestor

## What this video covers
- Fetching data from two public REST APIs (Open-Meteo and REST Countries)
- Handling timeouts on HTTP requests
- Retrying failed requests with tenacity
- Saving raw JSON responses to disk
- Using `requests.Session()` for connection reuse

## New files introduced in this video
- `src/ingestor.py`
- `data/raw/.gitkeep`
- `requirements.txt`

## New concepts introduced in this video
- HTTP GET requests
- JSON parsing
- Exception handling
- Retry logic with tenacity
- File I/O for persisting raw data

## How to run
```bash
cd dataflow-py/video-01-ingestor
python3.11 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
export RESTCOUNTRIES_API_KEY=your-key-here
python src/ingestor.py
```
Check `data/raw/` for timestamped JSON files.

> **REST Countries API key:** Create a free key at [restcountries.com](https://restcountries.com/). Open-Meteo does not require a key.

## Prerequisites
- Python 3.11+
- Internet access
- Free REST Countries API key (v5)
- Virtual environment (recommended)

## Common errors and fixes
1. **ConnectionTimeout** — The API took too long to respond. Fix: increase the `timeout` parameter in your request call.
2. **JSONDecodeError** — The response was not valid JSON. Fix: print the raw `response.text` before calling `.json()` to inspect what came back.
3. **ModuleNotFoundError** — Python cannot find installed packages. Fix: activate your virtual environment and run `pip install -r requirements.txt`.

## What's coming in the next video
You'll learn to validate raw API responses with Pydantic v2 before doing anything with the data.
