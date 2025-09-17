\# Sandboxed AI Red-Team — Semester Project (Dan Huynh, UNC InfoSci)



\## One-line description

A small, reproducible test harness that probes a local/sandbox LLM for realistic failure modes, records results with provenance, and evaluates simple mitigations — all under a strict rules-of-engagement and responsible-disclosure process.



\## Objectives

\- Demonstrate 2–3 realistic model failure modes (e.g., instruction-following drift, jailbreak-like behaviour, hallucination steering).

\- Quantify pre/post mitigation effects with reproducible metrics (attack success rate, false positive rate, latency/overhead).

\- Produce a sanitized public artifact (repo + 5–8 page technical report + 5–10 min demo) and private raw logs for faculty/ITS review.



\## Scope (what I will do)

\- Models: \*\*local / sandboxed only\*\* (e.g., distilgpt2, small Hugging Face models).  

\- Tests: parameterized prompt templates that exercise behavior patterns (no exploit payloads committed publicly).  

\- Output: raw logs stored locally (not pushed), sanitized findings (hashes, metrics) published.  

\- Timeline: Sep 17 → Nov 11, 2025 (deliverables: repo, report, demo).



\## Safety \& compliance (summary)

\- No testing on UNC production services or third-party production APIs without explicit written permission.  

\- No use or publication of PII. Raw logs remain private and are only shared with approved faculty/ITS reviewers.  

\- Responsible disclosure: any high-severity finding will be shared privately with relevant owners and faculty sponsor before any public mention.



\## Methods (high level)

\- Harness feeds parameterized prompts → model (local/dev) → collects outputs + metadata (model version, seed, timestamp) → scorer identifies candidate failures → mitigation loop tests defenses (prompt wrappers, simple classifiers, rejection sampling) → metrics reported pre/post.



\## Deliverables

\- Public (sanitized): GitHub repo (harness code, sanitized findings, metrics), 5–8 page technical report, 8-slide deck, 5–10 min demo video.  

\- Private: raw\_logs.csv (local), full prompt bank (private), faculty/ITS disclosure packet when needed.



\## Asks for reviewer

1\. Quick 15-minute ROE \& scope sanity check.  

2\. Pointer to ITS contact for disclosure sign-off if needed.  

3\. (Optional) Serve as faculty contact for disclosure/endorsement.



Repo (WIP): https://github.com/danchuynh22/ai-redteam-fall25 

Contact: Dan Huynh — dan.huynh@unc.edu



