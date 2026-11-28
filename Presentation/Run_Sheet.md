# Run Sheet: Fall Design Presentation (Assignment 13)

Team JDM: Danvanth Vanganuri, Jovan Jose Asker Fredy, Mohamed Aidja. Advisor: Giovani Abuaitah.
Project: Roost, a verified sublease marketplace for UC.

Deck: [JDM_Presentation_Final.pptx](JDM_Presentation_Final.pptx) ([PDF](JDM_Presentation_Final.pdf)). 10 main slides plus 5 backup slides (B1 to B5). Full speaker script is in each slide's notes.

**Time budget:** 10 min presenting + 5 min questions. Planned talk is 9:20, which leaves a 0:40 buffer.
**Timekeeper:** Mohamed Aidja during slides 1 to 7; Jovan Jose Asker Fredy during slides 8 to 10 (the timekeeper is never the person speaking). Signals: one hand up = 1 min left in your section, fist = wrap up now.

## 1. Slide schedule

| # | Slide | Speaker | Planned start | Hand-off line (last words on the slide) |
|---|---|---|---|---|
| 1 | Roost: the problem and our answer | Jovan | 0:00 | "Here is who built it." |
| 2 | Team, advisor and roles | Jovan (each member says their own role line) | 0:40 | "So what does Roost actually do?" |
| 3 | Project overview | Jovan | 1:20 | "These come straight from our user stories." |
| 4 | User stories and system design | Jovan | 2:20 | **"That design only works inside some hard limits. Danvanth will walk through the constraints that shaped it."** |
| 5 | Constraints that shaped the design | Danvanth | 3:20 | "Here is where that leaves the build today." |
| 6 | Project progress | Danvanth | 4:30 | "Which brings us to the risks." |
| 7 | Top risks and our response | Danvanth | 5:30 | **"Those risks set our schedule. Mohamed will show the milestones and who owns each piece."** |
| 8 | Milestones and responsibilities | Mohamed | 6:30 | "Here is what we will deliver next." |
| 9 | Next project goals | Mohamed | 7:30 | "If we hit those, this is what you will see at the Expo." |
| 10 | Expected Expo demonstration; questions | Mohamed | 8:20 | "Thank you. We are happy to take questions." |
| — | End of talk | | 9:20 | Buffer 0:40 |
| B1 to B5 | Backup: requirements, advisor log, verification, design changes, AI use | Owner of the question | Q&A only | |

## 2. Speaking roles

| Member | Slides | Planned time | Section |
|---|---|---|---|
| Jovan Jose Asker Fredy | 1 to 4 | 3:20 | Problem, team, overview, stories and architecture |
| Danvanth Vanganuri | 5 to 7 | 3:10 | Constraints, progress, risks |
| Mohamed Aidja | 8 to 10 | 2:50 | Milestones, next goals, Expo demo, opens Q&A |

The largest gap is 30 s (Jovan vs. Mohamed), inside the 30 s target. If a rehearsal shows Jovan running long, cut slide 3's spoken detail, not Mohamed's time.

## 3. Ninety-second checklist before we are called

- Deck open from the USB copy on the instructor's computer, in Slide Show from slide 1.
- Presenter view (notes) on the laptop screen if available; nobody reads the slides.
- Live site open in a second tab: https://roost-uc-sublease.vercel.app (only for a question; the talk does not depend on it).
- Timekeeper has a visible timer.

## 4. Anticipated questions

Rule: the owner answers first; a teammate adds only if the owner hands off. For anything unresolved, say so, then name the next step.

| # | Question | Owner | Short answer | Backup |
|---|---|---|---|---|
| Q1 | Why not just use Facebook groups or Craigslist? | Jovan | Anyone can post there. Roost only admits UC email addresses, matches the whole term instead of overlapping dates, and shows landlord consent and the fee split before you message. | 3 |
| Q2 | How do you know someone is really from UC? | Danvanth | A database trigger rejects any address not ending in `@mail.uc.edu` or `@uc.edu` before an email is sent; the emailed link proves the person owns the mailbox. UC SSO needs IT approval (CON-06). | 5 |
| Q3 | What if UC Mail puts your sign-in links in junk? | Danvanth | That is our top risk (RK1, RK12). Custom SMTP is task T19 and first in priority; the pass bar is 19 of 20 test emails in the inbox within 60 s (NFR-09). | 7, B3 |
| Q4 | How does Fair Housing screening work, and who decides the phrase list? | Jovan | **Not fully resolved.** Design: a database trigger checks title and description against a versioned phrase list; a match holds the listing for staff review, and any screening error fails closed (REQ-05, NFR-04). Phrase list v1 is reviewed by our advisor at M4 (Dec 4). Whether UC legal needs to sign off is still open; next step is to ask the advisor who at UC owns that. | 7, B2 |
| Q5 | Why did you drop property-manager approval? | Jovan | Our advisor asked for landlord consent and a fee split instead; the lease already gives the landlord control, and we had no real manager to test with (RK6). REQ-11 to 14 are withdrawn; REQ-20 replaces them. | B1, B4 |
| Q6 | Is the chat end-to-end encrypted? | Mohamed | No, by an advisor decision on Oct 25: encrypted in transit and at rest, deleted after 30 days, and only authorized staff can access it. End-to-end would block review of reported chats. | B2 |
| Q7 | How will you test accessibility? | Mohamed | axe-core in CI with 0 serious or critical violations, plus moderated NVDA and VoiceOver sessions doing search and message by keyboard only (NFR-01, T17). Every swipe already has a button and an arrow-key alternative. | 9, B3 |
| Q8 | Will browser-side search scale? | Jovan | At campus scale, low thousands of users and a few hundred listings (A-01), yes. NFR-08 requires the first card in 2.5 s and filters in 200 ms with 200 listings; we recheck at M8. | 5 |
| Q9 | What does it cost to run? | Danvanth | $0 during development on free tiers; about $25 per month for Supabase Pro at launch so the database does not pause; Google APIs have a daily quota and budget alert (CON-01). | 5 |
| Q10 | Who at UC sets the rules for keeping student chat data? | Danvanth | **We do not know yet** (GQ-13). Our 30-day deletion is our own rule. Next step: the advisor is pointing us to UC IT security or General Counsel. | B2 |
| Q11 | What if one of you is on co-op in the spring? | Jovan | Risk RK2. Each of us confirms spring status by Jan 15 (M5); tasks move to the others and the person on co-op takes review work. Everything is in the repository. | 7 |
| Q12 | Is the phone app real? | Mohamed | It runs today in Expo Go on local demo data. Moving it onto the shared Supabase backend is T20, due Feb 5 (M6). | 4, 8 |
| Q13 | Is "distance" straight-line or travel time? | Jovan | Straight-line from campus center for now (A-03). Whether to switch to transit time is an open advisor question (GQ-11). We also show the nearest shuttle and Metro stop. | B2 |

## 5. Rehearsal log

Log at least one full-group timed rehearsal before the deck freezes. Fill in real times; do not estimate.

| Date | Where | Who attended | Total time | Jovan (slides 1-4) | Danvanth (5-7) | Mohamed (8-10) | Changes made after |
|---|---|---|---|---|---|---|---|
| | | | | | | | |
| | | | | | | | |

Target: total 9:00 to 9:30. If the first run is long (most run 15 to 25% over), cut content from the notes, not speaking speed.

## 6. Remaining submission items (each member)

- [ ] Deck uploaded to the LMS as `JDM_Presentation_Final` before class (one member).
- [ ] Recorded 5 to 10 min video of the same deck; short test clip checked first.
- [ ] Deck link and video link in our row of the Senior Design Team Table spreadsheet.
- [ ] Each member submits the slides and video on Canvas with all three names.
- [ ] Backup copy on USB or offline storage, opened on a machine that is not ours.
- [ ] Three peer reviews each, of teams near our row, in their first empty Peer-Reviews column, ending with your email; the list and comments submitted on Canvas. A review must cite a specific slide or claim and suggest an action or ask a clarifying question.
