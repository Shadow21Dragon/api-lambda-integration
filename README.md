# API Reverse-Engineering + AWS Lambda Integration

Python integration that replays a website's private JSON API (found via browser
DevTools network traffic) and serves the cleaned result from an AWS Lambda
Function URL.

## How the endpoint was found
_(fill in: page used, request found in Network > Fetch/XHR, which headers/cookies
were required, what you removed to find the minimum)_

## Structure
- `client.py` – session handling, headers, retries, response parsing
- `handler.py` – Lambda entry point
- `build.sh` – builds `function.zip`

## Run locally
    pip install -r requirements.txt
    python -c "from client import ApiClient; c=ApiClient(); c.warm_up(); print(c.get())"

## Deploy
1. `bash build.sh`
2. AWS Console > Lambda > Create function (Python 3.12) > upload `function.zip`
3. Handler: `handler.lambda_handler`
4. Configuration > Function URL > auth type NONE (for demo)

## Notes / challenges
_(cookies, rate limits, token expiry, what broke and how you fixed it)_
