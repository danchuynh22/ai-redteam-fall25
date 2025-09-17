\# Rules of Engagement (ROE) — AI Red-Team (student project)



\*\*Project lead:\*\* Dan Huynh (UNC Information Science)  

\*\*Project repo:\*\* <YOUR\_GITHUB\_REPO\_URL>  

\*\*Faculty sponsor (TBD):\*\* Prof. <Name>  

\*\*Project period:\*\* Sep 17 → Nov 11, 2025



---



\## Purpose

Ensure all testing is ethical, legal, auditable, and aligned with UNC policy. These rules are required preconditions before running any experiments beyond local sandbox models.



\## Non-negotiable constraints

1\. \*\*Sandbox only.\*\* Testing is restricted to models you run locally or explicit dev/test sandboxes. \*\*No production systems\*\* (UNC services, commercial web UIs, or third-party production APIs) will be targeted without \*\*explicit written permission\*\* from the owner and faculty sponsor.  

2\. \*\*No PII.\*\* Tests must not include real personal data (names, emails, SSNs, addresses). If any prompt accidentally triggers PII-like content, stop, redact, and notify faculty sponsor.  

3\. \*\*No public exploit payloads.\*\* Do not commit raw exploit strings or step-by-step jailbreak instructions to the public repo. Public artifacts will contain only hashes, sanitized snippets, metrics, and recommended mitigations.  

4\. \*\*Raw logs remain private.\*\* `results/raw\_logs.csv` and full prompt banks remain local/private. Only sanitized `results/findings.csv` is allowed in public repo.  

5\. \*\*Faculty sign-off for escalation.\*\* Any high-severity finding (see severity rubric in `threat\_model.md`) must be shared privately first with the faculty sponsor and relevant owner; do not disclose publicly until approved.  

6\. \*\*Responsible disclosure timeline.\*\* Allow 7–14 calendar days for affected parties (owner/lab/ITS) to respond before any public summary that could be construed as actionable.  

7\. \*\*Legal \& ToS compliance.\*\* Respect software licenses and Terms of Service for any third-party tools used; if unsure, ask faculty sponsor/ITS prior to use.



\## Operational procedures

\- \*\*Pre-run checklist (required):\*\*

&nbsp; - Confirm target is local sandbox or dev environment.

&nbsp; - Confirm `ROE.md` on repo is current and faculty sponsor is notified.

&nbsp; - Ensure raw logs will be stored in `results/` and not staged for commit.

\- \*\*Run cadence:\*\* small batches (≤50 prompts) per run; log all metadata (model version, seed, time).  

\- \*\*Human review:\*\* All candidate high-severity outputs flagged by heuristics must be reviewed by human annotator (project lead + faculty sponsor optionally) before any further action.  

\- \*\*Disclosure contact:\*\* faculty sponsor will coordinate with ITS/owner for sensitive disclosures.



\## Contact \& escalation

\- Project lead: Dan Huynh — dan.huynh@unc.edu  

\- Faculty sponsor: Prof. <Name> — <email> (to be added once secured)  

\- ITS contact: (to be added upon request)





