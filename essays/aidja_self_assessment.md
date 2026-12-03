# Self-Assessment Essay: Mohamed Aidja

CS5001 Senior Design I, Fall 2026 · Team JDM · Project: Roost, a verified sublease marketplace for UC

## The project

Roost is a sublease marketplace that only UC email addresses can join. Students leaving for co-op post their rooms, and seekers find rooms that cover their whole term, ranked by roommate fit, then chat privately with the host. My part of the team owns the user-facing screens, real-time chat, accessibility and continuous integration, and I was the test lead for our test and validation plan.

## How my education prepared me

Software Engineering taught me to plan verification alongside requirements, which is what the test plan does: every requirement has a test group, and every metric has a threshold and a trial count. Database Management and Information Security prepared me to write tests that attack our own access rules: reading another user's chat, forging a system message, or uploading into another user's photo folder. Data Structures and Algorithms and Computer Networks helped me reason about real-time message delivery and the latency targets we set for chat.

## How my co-op prepared me

As a full-stack software development intern at BirthdayMessaging.io, I built React components, REST endpoints in FastAPI, PostgreSQL data models and authentication for a messaging product used by real customers. Roost's chat (threads, messages, contact sharing and deletion after 30 days) is the same kind of system. The code reviews and deployment workflow there shaped the Definition of Done in our test plan: every pull request reviewed, CI green, and no secret in client code.

## Motivation

I wanted a capstone that real people would use and that I could help design end to end, not just one feature. Roost combines the things I care about most: full-stack development, privacy and accessibility. Building something a blind student can use without sighted help matters to me as much as the features do.

## What I did this semester and what I learned

I wrote the D0 High-Level Design, which set up the component structure (C1 to C8) that every later document and the final report still use. I helped review D2. In Week 10 I led the test plan: I wrote the messaging, privacy, access-control and accessibility cases and the environment and pass/fail rules, and made the test-numbering change that kept the test plan and the technical specification in agreement. I presented the milestones, next goals and Expo demo in our fall presentation and kept time for my teammates. The biggest lesson was that a test is only useful when its expected result is exact. "Works" is not a result; "0 rows and a 403 with code 42501" is.

## Self-evaluation

I am proud of the test plan's precision and of the D0 structure lasting all semester. I need to contribute more code next semester. Most of my fall work was design and verification while the prototype was built by a teammate, and I also did not log my hours as I went. Next semester I will judge my success by three things: CI runs lint, build, unit tests and the RLS checks on every pull request by M8; every route has 0 serious or critical accessibility violations, and both screen-reader testers complete the search-and-message task; and the phone app runs on the shared Supabase backend by Feb 5.
