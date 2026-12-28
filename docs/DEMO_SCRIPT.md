# Two-to-three-minute demo plan

Record only after restoring and rerunning the live application. This file is a recording script, not proof a recording exists.

## Opening
"Recruiting Insights is a prototype that lets recruiting teams ask questions in plain English. I used demo data and defined the business metrics in a Snowflake semantic view."

## 1. Business overview
Prompt: Across all dates, show the total number of applications, total number of offers, and total number of accepted offers.

Explain the distinction between applications, offers, and accepted offers. Historical outcomes were 1,436 / 46 / 33; check the current dataset before citing them.

## 2. Chart and summary
Prompt: Show the number of applications by department across all dates, sorted from highest to lowest.

Show the Chart, then Data, then Summary. Historical Engineering count was 440. Explain that the summary describes results; it does not establish why a department attracts more applications. Chart category ordering may differ from SQL ordering.

## 3. Explicit metric comparison
Prompt: Rank recruiters by offer acceptance rate across all dates. Include offer count, accepted offer count, and offer acceptance rate as a percentage. Sort from highest to lowest acceptance rate.

Choose RECRUITER for Group by and OFFER_ACCEPTANCE_RATE_PCT for Metric. Show denominators in the table. Avoid equating this metric with overall recruiter performance; workloads and sample sizes differ.

## Closing
"This demonstrates natural-language querying, a chart, and a simple result-derived summary. The prototype still needs broader evaluation, access-control validation, and user feedback."

For a public recording, show the application rather than private workspaces. Keep credentials, unrelated tabs, and personal notifications out of frame. Add the eventual video link to README.
