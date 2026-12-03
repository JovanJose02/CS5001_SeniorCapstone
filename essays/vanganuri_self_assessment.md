# Self-Assessment Essay: Danvanth Vanganuri

CS5001 Senior Design I, Fall 2026 · Team JDM · Project: Roost, a verified sublease marketplace for UC

## The project

Roost lets UC students who leave for a co-op fill their room for one term, and lets students, faculty and staff who need a room for exactly that term find one from someone they can trust. Only UC email addresses can join. My part of the team owns identity, access and security: sign-in, email delivery, the database access rules and staff review. This semester I also built the working prototype that the rest of the design now describes.

## How my education prepared me

My computer science coursework in databases and software engineering prepared me for the core of Roost's design, which puts the rules in the database. Every table has row-level security, and CHECK constraints and triggers enforce what the client cannot be trusted to do. Writing those policies, and the 28 scripted checks that test them, drew on what I learned about relational design and about testing as part of development rather than after it.

## How my co-ops prepared me

At Copeland I worked with Microsoft SQL Server on logging, data integrity and application testing in an enterprise IT team. That is where I learned to care about what data is stored and who can read it. At Candle I built and maintained a production website in a fast-moving remote startup, which taught me to ship working software quickly and improve it in small steps. Running my own agency, building with Next.js, Supabase and the Claude API for clients, gave me hands-on experience with the exact stack we chose for Roost, so I could get the prototype running within days of our advisor asking for it.

## Motivation

Subleasing at UC happens in open social media groups where anyone can post and nobody is verified. I wanted to build the trust layer that is missing. Only real UC people get in, contact details stay private until you choose to share them, and the system, not the honor code, enforces the rules.

## What I did this semester and what I learned

In the first half I worked on the shared design: the project description, the user stories and the D0 diagrams. From Week 7 I built the Roost prototype: the web app and phone app, distance search, the map, roommate matching and the fee split. After our advisor meeting I moved the app onto Supabase for accounts, shared listings, photos and live chat. I then switched sign-in to an emailed link, added real UC shuttle stops, ran a security pass (Next.js security upgrade, locked-down address lookup, security headers) and wrote the written update to our advisor. I learned how much faster a small team can move when the platform enforces security for you. I also learned that a prototype that runs ahead of the documents creates reconciliation work for teammates. Next time I would sync with the team before each big change.

## Self-evaluation

I am proud that the team ended the semester with a live product that our advisor and classmates can actually use, not just a design. The thing I most need to finish is email delivery. Until custom SMTP is set up (T19), only team members receive sign-in links, which blocks the class test. Next semester I will judge my success by three things: at least 19 of 20 sign-in emails reach a real `@mail.uc.edu` inbox within 60 seconds, every RLS check passes in CI on each release, and the staff review screen and key hardening are done before the class announcement.
