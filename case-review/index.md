# A daily review of every stuck case

Claude Code · Salesforce, Jira, Slack · 2026

How I replaced a weekly sweep of escalated cases with an AI-drafted review three times a weekday, where I approve every change.

## How it works

1. **Salesforce, Jira, Slack**: every escalated, waiting, or pending case
2. **One line per case**: and a drafted next step
3. **My approval card**: approve, edit, redirect, or overrule (I approve this step or can undo it.)
4. **Write and log**: Salesforce, Jira, or Slack

Every time I correct a draft, the case can become a test. A regression suite replays those corrections against new versions of the workflow.

## Before

Escalated, waiting-on-engineering, and pending cases were checked by hand against a weekly checklist, and the context for each one lived in three places: the case, the Jira ticket, and the Slack thread.

## What I built

- Three runs a weekday that pull every escalated, waiting-on-engineering, and pending case with its Jira ticket and Slack thread.
- A one-line summary per case and a drafted next step: a note to Tier 1, an email to the customer, a Jira filing, or a Slack reply.
- An approval card for each decision. On my yes it makes the Salesforce change, files the ticket, or sends the reply, and logs it.
- A full pass each morning and lighter passes later that cover only what moved.
- A regression suite built from the workflow's own past mistakes.

## What changed

- Every escalated case gets looked at three times a weekday instead of once a week.
- Most drafts go out as written, so my time goes to the cases that need judgment.
- The regression suite caught a bug that would have sent Tier 1 a placeholder where a ticket number belonged.

## How I kept it safe

- Nothing changes in Salesforce until I approve the exact text on the card.
- Each case is rechecked right before a write runs, and every write is logged.
- A scope check keeps findings about a whole property from going to a single customer.
- Reads go through a read-only Salesforce connector; writes run only through approved scripts.

## Next

Feed it the nightly call transcripts, so a claim about what was said on a call can be checked before a reply goes out.

Contact: [LinkedIn](https://www.linkedin.com/in/aneesh-khan-1820b6b5/) or aneesh@aneeshkhan.com. Updated December 15, 2026.
