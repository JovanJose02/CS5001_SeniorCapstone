# Self-Assessment Essay: Jovan Jose Asker Fredy

CS5001 Senior Design I, Fall 2026 · Team JDM · Project: Roost, a verified sublease marketplace for UC

## The project

Roost helps UC students who leave for a one-term co-op fill their room, and helps people who need a room for exactly that term find one, from someone they can trust. Only UC email addresses can join. Listings are matched to the whole term and ranked by roommate fit, and every listing states landlord consent and the sublet fee up front. My part of the team owns listings, search and Fair Housing screening, and I keep the design record: the requirements, the technical specification, the test plan and this report.

## How my education prepared me

Software Engineering gave me the tools I used most this semester: user stories, requirements written so that they can be tested, and the habit of tracing each requirement to a design element and a test. Database Management prepared me for the Supabase design, where the rules live in Postgres as CHECK constraints, triggers and row-level security rather than in application code. Data Structures and Algorithms showed up in the whole-range date match and the roommate-fit score, where getting the boundary cases right matters more than raw speed. My Statistics minor shaped the test plan's measured experiments: recall and false-positive targets for screening, p75 and p95 latency thresholds, and fixed trial counts instead of "it seemed fast".

## How my co-op prepared me

At Knorr-Bremse Bendix I built dashboards, automated reporting and an AI assistant on top of live manufacturing data. I learned to integrate a model into a larger system rather than treat it as a standalone demo. I also learned that the hard part is usually the data and the edge cases, not the model. Working with cross-functional engineers taught me to write for readers who were not in the room. That carried over into keeping Roost's documents consistent enough that someone outside the team could build from them.

## Motivation

I wanted a capstone where the engineering is real and the users are people I know. Every UC student who has gone on co-op has faced the empty-room problem. Building a fair, accessible and private marketplace for them pushed me to take legal and ethical constraints as seriously as technical ones.

## What I did this semester and what I learned

I wrote or led the user stories, the D1 and D2 detailed designs, the A8 schedule and effort plan, the requirements document, the technical specification, my sections of the test plan, the first four slides of the presentation and this final report. The most important lesson came in Week 8. Our advisor moved us to Supabase, and within two weeks Danvanth's prototype made most of my D2 backend design obsolete. I learned that a design document is useful only while it matches what is being built. I spent Week 9 realigning every document to the prototype, withdrawing requirements instead of quietly deleting them, and keeping the old design as a record. I also learned to put a number on "done": every requirement in our plan now has a test with a threshold.

## Self-evaluation

I am proud of the traceability work: 45 requirement and constraint IDs, each mapped to a design element and at least one test case, with no orphans. Where I fell short was tracking my own time and our team meetings. I reconstructed my notebook from commits rather than writing it weekly, and we kept no team minutes. I also designed too much detail (the outbox, the notification queue) before we had validated the platform with our advisor. Next semester I will judge my success by three things: whether Fair Housing screening meets its recall and false-positive targets by M8, whether at least 4 of 5 class testers can find a room and message its host within 3 minutes, and whether I log my hours every week.
