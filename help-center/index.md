# A help center our AI agent can answer from

Salesforce Knowledge · AI support agent · 2026

How I rebuilt the knowledge base behind our AI support agent and our public help site over a few days of releases.

## How it works

1. **Real cases, Jira, Slack, calls**: what residents actually ask
2. **Evidence pack per topic**: keep, merge, rewrite, or retire
3. **Draft with Claude**: checked against test logins
4. **My approval**: every article, by hand (I approve this step or can undo it.)
5. **Release and resync**: one-command rollback ready (I approve this step or can undo it.)

## Before

The AI agent could only answer from articles it could read. Some were in a format it skipped, many still carried years-old text, and some questions residents asked every day had no article at all.

## What I built

- An evidence pack for each topic from real cases, Jira tickets, Slack threads, and call transcripts, with a keep, merge, rewrite, or retire call on every article.
- New and rewritten articles drafted with Claude, with every how-to checked screen by screen against test logins in the app and admin portal.
- Articles converted to the format the AI agent reads, and retired links redirected.
- A restyled public site where the agent's answer shows above the search results.
- Internal guides for the Tier 1 team on what to check before escalating.

## What changed

- The AI agent can read every public article, and most of the outdated ones are rewritten or retired.
- When I replayed questions the agent had missed before the rebuild, most now get a better answer.
- A contact form that hadn't created a single case in a year, because guests couldn't create cases, is gone.

## How I kept it safe

- A one-command rollback on every production release, and the AI agent resynced after each one.
- Every draft approved by hand, and no known-bug text in public articles.
- Coworker and resident details scrubbed from every screenshot.
- A sandbox test of Salesforce's newer site framework on a phone before deciding whether to move.

## Next

Let phone readership numbers decide whether to move the site to the newer framework, which loaded articles about three times faster in my test.

Contact: [LinkedIn](https://www.linkedin.com/in/aneesh-khan-1820b6b5/) or aneesh@aneeshkhan.com. Updated December 15, 2026.
