# Agent 3 – Growth Analyst

[← All agents](../../README.md)

> **Job:** Turn the shop's data into a Monday report and a plan before each key date.

**Status:** planned. Nothing is built yet.

## Planned jobs

| Job | Trigger | Output |
|---|---|---|
| Monday report | Monday, 7:00 Bogotá time | Three biggest changes, why, and three actions |
| Occasion run-up | Three weeks before each key date | Expected orders, stems and campaign draft |
| Forecast check | After each occasion | Forecast against actual sales |

## Planned stack

n8n, BigQuery, Shopify, GA4, Meta Ads, Google Ads, Looker Studio and Claude.

## Limits

- Code computes every number. Claude only explains figures that a SQL view returned.
- There is no previous year of data yet, so the first run for each occasion is a plan, not a forecast.

## Ready to launch when

The report's numbers match Shopify's own reports for the same week, and a script finds no invented figure in five reports.
