# FocusLedger: a study ledger you cannot quietly rewrite

#daily-life-enhancement

## The problem

Students rarely lose study time in one dramatic moment. They lose it in fragments: twenty minutes of mathematics before breakfast, a short vocabulary session on the bus, an hour of coding after dinner, and ten distracted minutes that felt productive but were not. Those fragments are scattered across timers, notes, screenshots, and memory. At the end of a week, the honest question — "How much did I actually focus, and on what?" — is surprisingly hard to answer. Worse, when a learner shares progress with an accountability partner, a teacher, or a scholarship mentor, an editable spreadsheet asks the reader to trust every cell. The record can be improved after the fact, accidentally or deliberately, and nobody can tell.

FocusLedger starts from a simple idea: a focus record should behave a little more like a ledger and a little less like a diary. It records study sessions, totals minutes by day, and seals each entry into a SHA-256 hash chain. Every new entry includes a fingerprint derived from its own contents and the fingerprint of the previous entry. If someone later changes an old session, the chain no longer verifies. The point is not surveillance, and it is certainly not a blockchain product. The point is tamper evidence for a personal habit: the learner can prove that the history being reviewed is the history that was recorded, in the order it was recorded.

## What I built

FocusLedger is deliberately small. The core logic in `app.py` uses only the Python standard library, so there are no packages to install before running the demo or the tests. A session captures the essential facts needed for reflection rather than a noisy stream of telemetry. The ledger can summarize focused minutes by day, which turns isolated sessions into a pattern a student can act on: Which days collapse? Which subjects receive short but frequent attention? Is a long session actually better than three shorter ones? A static web interface in `index.html` presents the same idea in a browser-friendly form and is designed for AWS Amplify Hosting, where a small static site is a natural fit.

The public repository is https://github.com/kxx115/focusledger and the public demo video is https://youtu.be/FINrgypQBwg . The repository includes the application code, tests, this article, and an MIT license. Running the project locally is intentionally boring: `python3 app.py` for the demo and `python3 -m pytest tests -q` for the tests. Boring setup matters for a daily-life tool, because a student who must fight dependencies before recording the first session will simply return to a notebook.

## The aha moment

My aha moment was realizing that the valuable feature was not another timer. The internet already has excellent timers. The missing piece was trust in the accumulated record. Gamification can motivate a streak, but it can also motivate editing the streak. Auditability works differently: it makes honesty the default and turns a weekly review into a conversation about real behavior. A hash chain is a tiny mechanism, yet it changes the social meaning of the data. An accountability partner does not need access to a private account or a complicated dashboard; they can inspect a verified summary and ask better questions about the week that actually happened.

That insight also kept the design offline-first in spirit. Focus happens in libraries, classrooms, trains, and bedrooms where connectivity is unreliable or deliberately switched off. A tool for concentration should not demand attention to accounts, sync conflicts, or network errors at the exact moment a learner is trying to begin. Record first, verify always, and sync later if sync is added.

## Build tip: hash-chain your logs

A practical tip from this build is to hash-chain any append-only log whose history matters. Serialize each entry in a stable format, include the previous entry's hash, compute the new SHA-256 digest, and store that digest with the entry. Verification is then a simple walk from the first record to the last. This does not prove that the original entry was truthful — a person can still record a session that never happened — and FocusLedger does not claim otherwise. What it proves is narrower and useful: after recording, the history has not been quietly rearranged. Naming that boundary clearly is part of building trustworthy software.

## Cost and deployment status

Local use costs zero. The intended production shape is a static site on AWS Amplify Hosting, designed to fit within the AWS Free Tier for a small project, subject to account eligibility, current free-tier terms, and actual usage. No paid service is required by the code in the repository, and the running cost for a personal static deployment should be near zero while it remains within free-tier limits.

I also want to be explicit about what is not done. **FocusLedger is not live on AWS Amplify yet, and I am not claiming a public Amplify URL.** Deployment was paused because creating or using an AWS account for the free tier may require a payment card, and I chose not to bind a card solely for this hackathon. The static interface is ready to connect to Amplify Hosting from the public GitHub repository, and the next step is to deploy it from an eligible AWS account, verify the public URL during judging, and update the README with that verified address. Until then, the honest status is: code public, demo public, Amplify deployment pending. I would rather submit a truthful boundary than a decorative link.

## Lessons and next steps

The main lesson was that constraints improved the product. A dependency-free core forced the data model to stay understandable. A static front end forced the experience to stay focused. The no-card boundary forced an honest deployment story instead of vague claims. Next, I would deploy the static UI on Amplify, add exportable verified summaries, support optional sync without weakening the local-first model, and test the review flow with students who already use accountability partners. FocusLedger will not make anyone study. It can, however, make the record of studying harder to fudge and easier to learn from — and for a daily habit, that is enough to matter.
