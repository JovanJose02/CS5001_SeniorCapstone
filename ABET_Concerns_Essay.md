# ABET Concerns Essay: Roost

Team JDM: Danvanth Vanganuri, Jovan Jose Asker Fredy, Mohamed Aidja. Advisor: Giovani Abuaitah.
Version 2.0 (2026-11-28). It updates the Week 3 constraints essay to match the design as it stands in [Technical_Specification.md](Technical_Specification.md) v2.0.2. The differences are listed at the end.

Roost is a sublease marketplace that only UC email addresses can join. It holds people's addresses, photos, habits and private messages, and it publishes housing advertisements. Those two facts drive most of the concerns below. Each one is tied to a constraint (CON-nn) in the [Requirements Document](Requirements_Document.md) §8, so it is enforced by the design rather than left as a good intention.

## Economic

The team has no funding and no revenue, so the project has to cost nothing during development and very little at launch (CON-01). We built on managed free tiers (Vercel Hobby, Supabase Free, Google's monthly free usage, OpenStreetMap) instead of renting servers. That choice shaped the architecture. Search and roommate ranking run in the browser instead of on a paid search service, the 30-day chat deletion runs as a pg_cron job inside the database instead of on a separate worker, and Google API keys carry daily quotas with a budget alert so a bug or an abuser cannot run up a bill. The one planned cost is Supabase Pro at about $25 per month before the spring class test, because the free plan pauses an idle database, and a paused site would fail the uptime requirement (NFR-11). We also decided against paid placement or boosted listings. Roost would earn nothing from them, and they would let whoever pays most crowd out everyone else.

## Security and privacy

Every user is a real, identifiable member of UC, and the data is personal: home addresses, photos of rooms, roommate habits and private chats. We treated privacy as a requirement, not a feature (CON-02, NFR-02, NFR-03). All access rules live in the database as row-level security on every table, so a modified client cannot get around them, and 28 scripted checks test them. A user's email is never shown to anyone until that user presses Share in a specific chat. Names shown to others are set by database triggers, so a user cannot pose as "UC Housing". Secrets stay in server environment variables and never ship to the browser (NFR-12).

The hardest privacy decision was chat encryption. End-to-end encryption would keep even us from reading messages. But it would also make it impossible to review a reported scam conversation, and it does not fit 30-day server-side deletion. After discussing the trade-off, our advisor decided on 2026-10-25 that encryption in transit and at rest, deletion after 30 days, and access limited to authorized staff is the right balance. The Week 3 essay planned to keep threads for 90 days for disputes. We cut that to 30 days: messages are kept for the shortest time that still covers a dispute about one term's arrangements. Who at UC formally owns the student-data retention rule is still an open question (GQ-13).

## Legal

Housing advertisements are regulated. The Fair Housing Act (42 U.S.C. §3604(c)) forbids listings that state a preference based on race, religion, sex, familial status, disability and other protected classes, and Ohio R.C. 4112 adds ancestry and military status (CON-03). A student-run marketplace is exactly where phrases like "no kids" or "Christian household preferred" appear. So Roost offers no filter on any protected characteristic, the roommate questions ask about habits (noise, cleanliness, guests), not identity, and listings will be screened against a versioned phrase list before they are published (REQ-05). If screening fails for any reason, the listing is held, never published (NFR-04). This is the least finished part of the design. The phrase list needs the advisor's review and possibly UC legal sign-off, and our readiness plan targets it first (README §3.7).

A second legal concern is the lease. Many leases forbid subletting without the landlord's consent. We replaced an early design, in which property managers approved each subleaser inside Roost, with a required landlord-consent statement on every listing (REQ-20), which the database enforces. It is still an honor-system statement. Whether to require proof, such as a lease clause, is open (GQ-14). Third-party terms bind us too (CON-09). We store only Google Place IDs, never cached ratings, and we call OpenStreetMap's geocoder at most once per second with an identifying User-Agent.

## Ethical

Beyond what the law requires, a marketplace can quietly favor some users. We avoided ranking by recency or payment. The roommate-fit ranking is explainable (a percentage from six self-rated scales), and **Show all** always reveals what the ranking hid. Listings must state rent, dates, fees and who pays them up front, which leaves less room for bait-and-switch scams. Any user can report a listing (REQ-23). Listings that have not been reconfirmed in 10 days are labelled "may be taken", so seekers do not chase stale offers.

**Use of AI tools.** The team used Claude Code (Anthropic) to help draft and revise course documents. It revised the presentation deck and drafted the run sheet. For this final report it reconciled the specification and test plan, redrew the current diagrams, ran the traceability check and drafted the report text. The team checked every claim against the repository and the running prototype, and is responsible for all of the content. Inside the product, the one planned AI feature is suggested questions for a host (REQ-29). It is designed so that only a listing's public fields are ever sent to the model, never chats, emails or roommate ratings, and it has a hard daily spending cap. The advisor still has to approve what may be sent (GQ-15). AI use follows the course syllabus policy on generative AI.

## Social and accessibility

Housing is a basic need. A tool that only sighted users can operate would shut out the students who most need help finding it. Roost targets WCAG 2.1 AA (CON-04, NFR-01): every swipe has a button and an arrow-key alternative, motion respects the reduced-motion setting, and no status is shown by colour alone. The release requires one NVDA user and one VoiceOver user to find a room and message its host by keyboard alone. Opening Roost to `@uc.edu` faculty, staff and grad students, at the advisor's request, widens who benefits beyond undergraduates.

## Safety

Meeting a stranger to hand over a room carries real risk. UC-only sign-in (REQ-01) means everyone on Roost has a UC mailbox. That is not a background check, and we do not claim it is one. Contact details stay private until both people choose to share them, so a user can leave a conversation without having given out their email. Reported listings can be removed by staff. The Fair Housing screen also guards against harassment hidden in listing text.

## Changes from the Week 3 essay

| Week 3 essay | Now | Why |
|---|---|---|
| Message threads kept 90 days | Messages deleted after 30 days (REQ-22) | Advisor decision 2026-10-25; keep the minimum |
| Listings auto-expire after the move-out date | Status active, rented or removed; "may be taken" after 10 days without reconfirmation | Hosts mark a room rented when it is filled; stale listings are labelled |
| Working prototype targeted for the Week 7 review | Prototype live in Week 8 on Supabase | The advisor asked to move to Supabase, which replaced the custom backend |
| Legal section to be written | Fair Housing screening, landlord consent and third-party terms | Housing advertisements are regulated |
| No AI-use statement | AI use recorded above | Course policy |
