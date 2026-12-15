# Routing that doesn't wait on a person

Salesforce Omni-Channel · Tier 1 support · 2026

How I moved our Tier 1 team from picking cases out of a shared queue to Salesforce pushing each new case to whoever's free.

## How it works

1. **New case**: email, phone, or text
2. **Routed queue**: anything that needs an agent
3. **Push to the freest agent**: by open capacity
4. **Agent accepts**: the case has an owner

When an agent signs off, a handback flow returns their open cases to the routed queue. Cases that shouldn't be pushed wait in a separate parked queue.

## How it went live

1. **Build in the sandbox**: weeks of live testing
2. **Scripted tests and a pilot**: 13 of 13 tests, two agents
3. **My go-live call**: after a read-only production check (I approve this step or can undo it.)
4. **Live, rollback ready**: one deploy undoes it (I approve this step or can undo it.)

## Before

New cases landed in one shared queue. Agents took them by hand or a teammate handed them out, and a lot of cases sat with no owner until someone noticed.

## What I built

- Omni-Channel push routing that sends each new case to the agent with the most open capacity.
- A parked queue, kept apart from the routed one, for cases that shouldn't be pushed.
- A handback flow that returns an agent's open cases to the queue when they sign off.
- A guard so nobody can claim a case around the router, and in-progress cases counted toward each agent's capacity.

## What changed

- New cases reach an agent in seconds instead of minutes.
- Nobody on the team spends time handing out work.
- After go-live I gave text and case pushes different alert sounds, after tracing a rise in missed text pushes to the two sounding alike.

## How I kept it safe

- Weeks of build and live testing in the sandbox, including 13 of 13 scripted tests and a two-agent pilot.
- A read-only production check before deploy, which caught a bug in the deploy package.
- A rollback that takes one deploy, and a same-day decision point to keep it or roll back.
- The team heard about every change before it went live.

## Next

A status form that asks Tier 1 for what each case status needs, already built and tested in the sandbox.

Contact: [LinkedIn](https://www.linkedin.com/in/aneesh-khan-1820b6b5/) or aneesh@aneeshkhan.com. Updated December 15, 2026.
