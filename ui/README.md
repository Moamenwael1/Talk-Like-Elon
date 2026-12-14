# Talk Like Elon — Web Interface

## Run

From the repository root:

    pip install -r requirements.txt
    uvicorn app.main:app --host 0.0.0.0 --port 8000

Open port 8000 in GitHub Codespaces.
Set the port visibility to Public.
Open /ui/ in your browser.

## API Configuration

The API_URL setting is located at the top of script.js.
By default, it uses the current server origin.

## Features

- Independent question answering
- Temperature and maximum token controls
- Seed configuration
- Model health status
- Response latency
- API error handling

This is an educational AI simulation,
not the real Elon Musk.
