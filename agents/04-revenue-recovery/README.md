# Agent 4 – Revenue Recovery

[← All agents](../../README.md)

> **Job:** Find sales about to be lost and draft one helpful message for each, for a person to approve.

**Status:** planned. Nothing is built yet.

## Planned jobs

| Job | Trigger | A person does |
|---|---|---|
| Leak scan: abandoned carts, unpaid orders, carts just under free delivery | Daily, 9:00 Bogotá time | Approves each message |
| Occasion reminders | Before last year's date (timing to confirm) | Approves each message |
| Newsletter and offers | Every two weeks and before key dates | Approves prices, discounts and sending |

Free delivery starts above COP 100,000. The exact cart range to follow up is still to be set.

## Planned stack

n8n, Shopify, HubSpot, BigQuery, WhatsApp templates, Claude and Slack approvals through agent 2.

## Limits

- Only customers who opted in, and at most one message per cart.
- No discount outside the approved offers list.
- Nothing is sent without a person's approval.

## Ready to launch when

Every recipient has a recorded opt-in, and a one-week dry run with nothing sent has been reviewed.
