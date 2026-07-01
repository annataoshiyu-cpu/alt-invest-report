# Alt Invest Daily Report

Generates a daily alternative-investment market digest (Private Equity, Private Credit,
Real Assets, Hedge Funds, Co-investment, and VC) in Chinese using the Groq API, then
emails it via Gmail SMTP.

## How it works

`generate_report.py`:
1. Builds a prompt covering the six alt-investment sectors for the current date.
2. Calls the Groq API (`llama-3.3-70b-versatile`) to generate the report.
3. Sends the result by email via Gmail SMTP.

`.github/workflows/` runs this script on a schedule, triggered externally by
cron-job.org (see the workflow file for the exact time).

## Setup

Requires Python 3.11+ and the `groq` package:

```bash
pip install groq
```

Set the following environment variables (as GitHub Actions secrets in CI):

| Variable | Description |
| --- | --- |
| `GROQ_API_KEY` | API key for the Groq chat completions API |
| `GMAIL_PASSWORD` | Gmail app password for the sending account |

## Usage

```bash
python3 generate_report.py
```
