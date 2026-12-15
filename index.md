# Aneesh Khan

Tech Support and AI Ops Lead at iApartments · Atlanta · Ten years in support

I run a support team across three countries and build the AI and Salesforce tools it works with.

iApartments makes smart-apartment technology: locks, thermostats, leak sensors, and the resident app. My team supports the residents and property staff who use it. I hire, train, and coach the agents and run the team day to day.

Contact: [LinkedIn](https://www.linkedin.com/in/aneesh-khan-1820b6b5/) or aneesh@aneeshkhan.com. Updated December 15, 2026.

## What I've built this year

- **New cases reach an agent in seconds instead of minutes.** I moved our Tier 1 team to push routing in Salesforce, so nobody hands out cases by hand anymore. How I kept it safe: Tested in the sandbox with a two-agent pilot first, with a one-deploy rollback ready. [Read how](https://aneeshkhan.com/routing/index.md)
- **Every public help article can now be read by our AI agent.** I rebuilt the knowledge base it answers from, so residents get answers the agent couldn't give before. How I kept it safe: Every article approved by hand, with a one-command rollback on each release. [Read how](https://aneeshkhan.com/help-center/index.md)
- **Every stuck case gets reviewed three times a weekday.** A Claude workflow drafts the next step for each escalated case, so my time goes to the ones that need judgment. How I kept it safe: Nothing changes in Salesforce until I approve it, and every write is logged. [Read how](https://aneeshkhan.com/case-review/index.md)
- **An AI vendor's email launch waited until it passed my tests.** Scripted test emails showed the agent missing handoffs, so I recommended holding the launch, and the vendor took on every fix I asked for. How I kept it safe: Test traffic only, each result checked in Salesforce and in the vendor's own log. [Read how](https://aneeshkhan.com/launch-hold/index.md)

## Lately (updated December 2026)

- **Two colleagues outside support now use Claude with Salesforce on their own.** I set up their access through one permission set, and the one who writes to cases can only add internal notes, each after his own yes.
- **Gave the team three quick checks to run before sending a technician:** the portal, a power cycle, and the batteries. I posted them to the team and coach on them through our weekly audit.
- **Signed order forms now route themselves.** A flow labels each one the way our Tier 1 team did by hand, and the teammate who handles hardware orders merges it onto the waiting case in one tap. I tested it in a sandbox signed in as him before it went live.

## How I run the team

- **Hiring and scheduling.** I hire for the Tier 1 team through our outsourcing partner, and when we lost a late-shift seat I rebuilt the schedule as lines the team bid on, and every agent accepted one.
- **Training.** New hires train on a sandbox queue of real cases, recorded calls, and quizzes before they take live work, with an internal hub they can come back to on live work.
- **Coaching.** I coach from a weekly AI-graded review of calls and cases, and I turned eight weeks of email audits into writing rules for the team's Slack writing coach.
- **Escalation.** I own the line between Tier 1, field technicians, and engineering: what each team handles, and what a good handoff looks like.

## Work history

- Feb 2023 to now: **Tech Support and AI Ops Lead**, iApartments. Inherited the support team and rebuilt it around AI and Salesforce automation.
- Apr 2022 to Dec 2022: **Tier 3 Support Lead**, First Alert (Resideo). Led escalations, moved support from Zendesk to Salesforce, and trained the team that took it over.
- Jan 2018 to Apr 2022: **Tier 2 Support Lead**, First Alert (Newell Brands). Led teams of 12 to 20 agents and QA-tested 40+ firmware releases.
- Apr 2016 to Jan 2018: **Tier 2 Support Lead**, Luma, acquired by First Alert. First support hire, before launch; grew support to 6 in-house and 12 outsourced agents.
- May 2015 to Apr 2016: **Junior Systems Engineer**, Georgia Tech Institute for Information Security & Privacy. Ran 25+ Linux and Windows servers for security research.

## Tools I use

Salesforce Service Cloud, Flows, Omni-Channel, Knowledge, SOQL, Jira, Slack, RingCentral, Claude Code, MCP servers, Python.

## Notes

- [Test the AI agent the way a resident would](https://aneeshkhan.com/notes/test-like-a-resident/index.md) (Dec 2026)
- [I measured my own dashboard and cut it to a dot](https://aneeshkhan.com/notes/measure-your-own-tools/index.md) (Dec 2026)
- [Every write waits for my yes](https://aneeshkhan.com/notes/every-write-waits/index.md) (Dec 2026)

## Open-source tools

I also publish the tools that come out of this work, from an AI-readiness grader for help articles to a read-only Salesforce connector for AI agents. [See all of them](https://aneeshkhan.com/portfolio/).
