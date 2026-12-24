# FocusLedger — AWS Amplify Your Ideas

Category: Daily life enhancement (#daily-life-enhancement)

FocusLedger is an offline-first study focus ledger. It records focus sessions, totals minutes by day, and links every entry into a SHA-256 hash chain so later edits to earlier records are detectable during an audit.

## Demo

- Public demo video (1:14): https://youtu.be/FINrgypQBwg
- Repository: https://github.com/kxx115/focusledger

## Run locally

```bash
python3 app.py
python3 -m pytest tests -q
```

The core uses only the Python standard library. `index.html` is the static web UI intended for AWS Amplify Hosting; `app.py` contains the ledger and hash-chain logic.

## Deployment status — honest boundary

**Not live on AWS Amplify yet.** No public Amplify URL is claimed in this repository. The static UI is ready to connect to Amplify Hosting, but deployment was not completed because creating/using an AWS account for the free tier may require a payment card, and this project will not bind a card solely for the hackathon. If an existing card-free AWS account becomes available, deploy `index.html` with Amplify Hosting and replace this section with the verified public URL.

Likewise, proof of installing/using the Amplify skill in the AWS Agent Toolkit is not claimed here unless separately documented with evidence.

## Cost

Local use costs $0. Intended Amplify static hosting is designed to fit the AWS Free Tier for a small static site, subject to AWS account eligibility, current free-tier terms, and usage; no paid services are required by the code in this repository.

## License

MIT — see `LICENSE`.
