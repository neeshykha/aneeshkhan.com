# A launch that waited for my tests

AI email agent · Vendor launch · 2026

How I tested an AI vendor's email agent with emails written the way residents write, and why I recommended holding its launch.

## How it works

1. **Test emails**: written the way residents and property staff write
2. **Agent replies**: test traffic only
3. **Graded twice**: in Salesforce and in the vendor's log
4. **My go or hold call**: against our escalation policy (I approve this step or can undo it.)

Each test checks what the agent said against what it did. A reply that says a person has the case, with no handoff behind it, fails.

## Before

The vendor's demo checked each reply on its own. It couldn't show whether the agent did what its reply said, like passing a case to a person.

## What I built

- Test emails written the way residents and property staff actually write, including replies to old threads.
- A grade for each one in two places, the case in Salesforce and the vendor's own log, against our escalation policy.
- A check of what the agent did against what it told the person.

## What changed

- The replies read well, but the tests showed the agent telling people it had passed them to a person when no handoff had happened.
- I recommended holding the launch, and the vendor took on every fix I asked for before we went further.
- I now grade every reply against what the agent actually did.

## How I kept it safe

- Test traffic only, with each result checked in Salesforce and in the vendor's own log.
- Grading compared each reply with the agent's actions, so a well-written reply couldn't pass on its own.

## Next

I've published an open-source version of these checks, with a made-up company and a synthetic agent. [See vendor-agent-uat-kit](https://github.com/neeshykha/vendor-agent-uat-kit)

Contact: [LinkedIn](https://www.linkedin.com/in/aneesh-khan-1820b6b5/) or aneesh@aneeshkhan.com. Updated December 15, 2026.
