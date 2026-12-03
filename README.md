# Roost: Final Design Report

**CS5001 Senior Design I, Fall 2026 · Team JDM · University of Cincinnati**
Report version 1.0 (2026-11-28), tag `cs5001-final`. Prototype: [roost-uc-sublease](https://github.com/trivinity/roost-uc-sublease), live at https://roost-uc-sublease.vercel.app

## Table of Contents

1. [Team Names and Project Abstract](#1-team-names-and-project-abstract)
2. [Project Description](#2-project-description)
3. [User Stories and Design Diagrams](#3-user-stories-and-design-diagrams)
4. [Project Tasks and Timeline](#4-project-tasks-and-timeline)
5. [ABET Concerns Essay](#5-abet-concerns-essay)
6. [PPT Slideshow](#6-ppt-slideshow)
7. [Self-Assessment Essays](#7-self-assessment-essays)
8. [Professional Biographies](#8-professional-biographies)
9. [Budget](#9-budget)
10. [Appendix](#10-appendix)

---

## 1. Team Names and Project Abstract

| Role | Name | Major | Email |
|---|---|---|---|
| Team member | Danvanth Vanganuri | Computer Science | vangandn@mail.uc.edu |
| Team member | Jovan Jose Asker Fredy | Computer Science | joseasjn@mail.uc.edu |
| Team member | Mohamed Aidja | Computer Science | aidjami@mail.uc.edu |
| Faculty advisor | Giovani Abuaitah | | abuaitgi@ucmail.uc.edu |

**Abstract.** Roost is a sublease marketplace for the University of Cincinnati that only UC email addresses can join. Hosts post rooms with landlord consent and a sublet-fee split. Seekers filter by whole-term dates and distance from campus, see rooms ranked by roommate fit, and chat privately. The prototype runs on Next.js and Supabase; Fair Housing screening is designed and due in spring 2027.

*(384 ASCII characters.)*

## 2. Project Description

**The problem.** UC students leave Cincinnati for one-term co-ops while still paying rent on a 12-month lease. Other students, and faculty, staff and grad students on short stays, need housing for exactly that term. Today they meet in open Facebook groups and on Craigslist, where anyone can post, dates rarely line up, and a seeker cannot tell whether the landlord allows the sublet.

**Our answer.** Roost is a web app (with an Expo phone app) where:

- only `@mail.uc.edu` and `@uc.edu` addresses can sign in, by a one-time emailed link;
- a listing appears only if its dates cover the seeker's whole term, and it shows the distance from campus and the nearest shuttle and Metro stop;
- rooms are ranked by how well the seeker's habits match the current household;
- every listing states landlord consent, the sublet fee and who pays it;
- chat is real-time, contact details stay hidden until each side presses Share, and messages are deleted after 30 days;
- listings with discriminatory preference language are held for review (Fair Housing screening, designed, built in spring).

**Where it stands.** The web prototype is live and covers 30 of the 36 active requirements and non-functional requirements; the other 6 are designed but not built. The gaps that matter are Fair Housing screening (REQ-05, NFR-04), the accessibility audit (NFR-01) and email delivery to real UC inboxes (NFR-09); see §3.7.

Full description: [Project-Description.md](Project-Description.md) · Requirements: [Requirements_Document.md](Requirements_Document.md) v2.0.

## 3. User Stories and Design Diagrams

### 3.1 User stories

Full stories, use cases and acceptance criteria: [User_Stories.md](User_Stories.md) v2.0. IDs are never reused; withdrawn items stay in that file, marked as withdrawn.

| Story | Who | Need | Requirements |
|---|---|---|---|
| US-01 | Host leaving for co-op | Only UC people can see and contact me | REQ-01 to REQ-03, REQ-06, REQ-10 |
| US-02 | Seeker relocating for one term | Rooms that cover my whole term, near campus | REQ-07, REQ-16, REQ-17, REQ-26 |
| US-03 | Property manager | ~~Approve the subleaser~~ **Withdrawn**, replaced by US-08 | (REQ-11 to REQ-14, withdrawn) |
| US-04 | Screen-reader user | Search and message without sighted help | NFR-01, NFR-10 |
| US-05 | Fair Housing reviewer | Discriminatory listings held before publishing | REQ-05, REQ-09, NFR-04 |
| US-06 | Seeker in a shared unit | Rooms ranked by roommate fit | REQ-19 |
| US-07 | Student without a car | Distance and nearest shuttle and bus stop | REQ-17, REQ-18 |
| US-08 | Host | State landlord consent and the fee split | REQ-20, REQ-25 |
| US-09 | Any student | Report a fake or unsafe listing | REQ-23 |
| US-10 | Seeker comparing | Save and compare 2 or 3 listings | REQ-24 |
| US-11 | Either chat party | Email hidden until I share; old chats deleted | REQ-21, REQ-22, NFR-02 |

### 3.2 Design documents

| Document | What it holds |
|---|---|
| [Requirements_Document.md](Requirements_Document.md) ([PDF](Requirements_Document.pdf)) v2.0 | REQ-01 to REQ-29, NFR-01 to NFR-12, CON-01 to CON-09, glossary, MoSCoW |
| [Technical_Specification.md](Technical_Specification.md) ([PDF](Technical_Specification.pdf)) v2.0.2 | Architecture, interfaces, endpoints, schema, stack, traceability (§6), design changes since D2 (§7), advisor record (§8) |
| [Test_Plan.md](Test_Plan.md) ([PDF](Test_Plan.pdf)) v1.1 | 76 test cases in groups TC-0nn (REQ), TC-1nn (NFR), TC-2nn (CON); success metrics M-01 to M-21; schedule to April 2027 |

### 3.3 Design diagrams (current)

The three figures below describe the design as it stands in Technical Specification v2.0.2. They replace the D0 to D2 figures wherever the two disagree. Sources are in [Final_figures/](Final_figures/) (Graphviz `.dot`).

**Figure 1 (D0 level): system block diagram.** Users, the Vercel-hosted web client and API routes, the Supabase services, and the external services.

![Figure 1](Final_figures/Fig1_D0_System_Block.png)

**Figure 2 (D1 level): the D2 components mapped to the prototype.** Each D2 component keeps its ID and name and shows what now does its job.

![Figure 2](Final_figures/Fig2_D1_Components.png)

**Figure 3 (D2 level): data model and listing states.**

![Figure 3](Final_figures/Fig3_D2_Data_Model_and_States.png)

**Earlier design records (kept as graded).** These describe the custom Node/Express backend that the team replaced with Supabase in Week 8. TS §7 lists every change. They are still valid for the algorithms that carried over: whole-range date match (D1 Algorithm A), the UC domain check (D2 Algorithm C), phrase screening (D2 Algorithm D) and the sign-in error paths (D2 Fig. 8).

| Record | Week | Superseded parts |
|---|---|---|
| [D0_High_Level_Design.pdf](D0_High_Level_Design.pdf), [D0_Block_Diagram.drawio](D0_Block_Diagram.drawio), data flows [1](D0_DataFlow_1_Verify_Account.drawio), [2](D0_DataFlow_2_Publish_Hold_Review.drawio), [3](D0_DataFlow_3_Search_And_Message.drawio), [4](D0_DataFlow_4_Approve_Subleaser.drawio) | 5 | Backend monolith, own JWT, outbox; data flow 4 (manager approval) withdrawn |
| [D1_Detailed_Design.pdf](D1_Detailed_Design.pdf) | 6 | Server search index (GiST), outbox poll |
| [D2_Detailed_Design.pdf](D2_Detailed_Design.pdf), [D2_figures/](D2_figures/), [Peer_Review_Notes.md](Peer_Review_Notes.md) | 7 | Figs. 1 to 6 (monolith, outbox, notification queue, approval); replaced by Figures 1 to 3 above |

### 3.4 Conventions

- **IDs.** Requirements REQ-nn, non-functional NFR-nn, constraints CON-nn; stories US-nn, use cases UC-nn, acceptance criteria AC-nn.k; components Cn (built by us), Gn (glue used by every component), En (external), interfaces In; tasks Tn; milestones Mn; risks RKn; open questions GQ-nn. IDs are never renumbered or reused. A dropped item stays in its table, marked WITHDRAWN.
- **Test IDs.** REQ-nn maps to group TC-0nn, NFR-nn to TC-1nn, CON-nn to TC-2nn; cases inside a group are TC-0nn.1, TC-0nn.2, and so on.
- **Status words.** *Built* or *In progress* = in the prototype at commit `71d351b`, verification pending; *Designed* = specified but not built; *Withdrawn* = removed from scope, with the reason logged.
- **Errors.** PostgREST codes as in TS §3.1 (401, 403/42501, 400/23514, 409/23505, 400/P0001); API routes return `{"error": "<code>"}`.
- **Data.** Dates ISO `yyyy-mm-dd`; timestamps UTC; money in whole US dollars; user ids UUIDs.
- **Diagram notation** is stated in each figure's caption.

### 3.5 Components and their purpose

| Component (D2 name) | Purpose | Built as |
|---|---|---|
| C1 Web Client | Every screen: sign-in, swipe/list/map, post, chat, compare; accessibility | Next.js app; Expo phone app (local data until T20) |
| C2 Identity | Admit only UC addresses and sign them in | Supabase Auth email link, `handle_new_user` trigger, allowlist |
| C3 Listing | Accept only valid, consented listings and manage their status | `listings` table with CHECKs and triggers |
| C4 Compliance Screener | Hold listings with discriminatory language; fail closed | Designed: database trigger + `phrase_list` (TS §3.6) |
| C5 Search & Match | Whole-term date match, distance, filters, roommate-fit ranking | `filterListings()`, `rankByFit()` in the browser |
| C6 Messaging | Private real-time chat, opt-in contact sharing, 30-day deletion | `threads`, `messages`, Realtime, RPCs, pg_cron |
| C7 Approval | *Withdrawn*: manager approval replaced by landlord consent in C3 | (none) |
| C8 Notification | Deliver the sign-in email to UC Mail | Supabase Auth email; custom SMTP is T19 |
| G1 Auth middleware | Refuse anonymous access everywhere | JWT + RLS on every table; `requireUser()` |
| G2 Configuration | Keep secrets and settings off the client | Environment variables, migrations 001 to 007 |
| G3 Logging & audit | Record reports and staff decisions | Platform logs, `reports`; staff audit is T23 |

### 3.6 Traceability matrix

Rebuilt on 2026-11-28 from Requirements Document v2.0, Technical Specification v2.0.2 §6 and Test Plan v1.1 §4. Component names are the D2 names (D2 Figure 1, TS §2.1).

**Check result:** 45 active IDs (25 REQ, 11 NFR, 9 CON). Every ID maps to a design component and at least one written test case. Every one of the 76 test cases maps to an active ID. Every component except the withdrawn C7 implements at least one requirement. **Orphans: 0 in either direction.** Withdrawn IDs (REQ-11 to REQ-14, NFR-07) have no rows, by the ID rules.

| Req ID | Requirement (short) | Priority | D2 component | Prototype or design element | Status | Test cases |
|---|---|---|---|---|---|---|
| REQ-01 | UC email or allowlist only | Must | C2 Identity | `handle_new_user` trigger, `email_allowlist` | In progress | TC-001.1, TC-001.2, TC-001.3 |
| REQ-02 | One-time link sign-in | Must | C2 Identity | Supabase Auth email link | In progress | TC-002.1, TC-002.2, TC-002.3 |
| REQ-03 | Anonymous requests refused | Must | G1 Auth middleware | RLS on all tables, `requireUser()` | In progress | TC-003.1, TC-003.2, TC-003.3 |
| REQ-04 | Invalid listing rejected | Must | C3 Listing | `listings` CHECK constraints | In progress | TC-004.1, TC-004.2, TC-004.3 |
| REQ-05 | Fair Housing screening holds flagged listings | Must | C4 Compliance Screener | screening trigger + `phrase_list` (TS §3.6) | Designed (list content: T4) | TC-005.1, TC-005.2, TC-005.3 |
| REQ-06 | Listing visible within 60 s | Must | C3 Listing | direct insert + RLS read policy | In progress | TC-006.1, TC-006.2, TC-006.3 |
| REQ-07 | Whole-range date match, term presets | Must | C5 Search & Match | `filterListings()`, `TERMS` | In progress | TC-007.1, TC-007.2, TC-007.3 |
| REQ-08 | Private real-time chat | Must | C6 Messaging | `threads`, `messages`, Realtime | In progress | TC-008.1, TC-008.2, TC-008.3, TC-008.4 |
| REQ-09 | Staff release/remove held listings, audited | Should | C4 Compliance Screener, G3 Logging & audit | staff RPC, `reviewed_by`/`reviewed_at` (TS §3.6) | Designed | TC-009.1 |
| REQ-10 | Host sees own listings; rented; re-confirm | Should | C3 Listing | `/mine`, owner RLS | In progress | TC-010.1 |
| REQ-15 | Real-time unread count | Could | C6 Messaging | `mark_thread_read`, bell | In progress | TC-015.1 |
| REQ-16 | Rent, bedroom, furnished filters | Could | C5 Search & Match | `filterListings()` | In progress | TC-016.1 |
| REQ-17 | Distance from geocoded address | Should | C5 Search & Match | `/api/geocode`, `lib/geo.ts` | In progress | TC-017.1 |
| REQ-18 | Nearest shuttle and bus stop | Could | C5 Search & Match, C1 Web Client | `lib/transit.ts`, stop map | In progress | TC-018.1 |
| REQ-19 | Roommate fit ranking, Show all | Should | C5 Search & Match | `lib/roommates.ts`, `rankByFit()` | In progress | TC-019.1 |
| REQ-20 | Landlord consent; fee split | Must | C3 Listing (replaces C7 Approval) | `landlord_consent` CHECK, `fee_split_pct` | In progress | TC-020.1, TC-020.2, TC-020.3 |
| REQ-21 | Email revealed only after Share | Should | C6 Messaging | `share_contact`, `get_contact` | In progress | TC-021.1, TC-021.2, TC-021.3 |
| REQ-22 | Chat deleted after 30 days | Should | C6 Messaging | pg_cron `roost-delete-old-chats` | In progress | TC-022.1, TC-022.2, TC-022.3 |
| REQ-23 | Report a listing once; staff remove | Should | C3 Listing, G3 Logging & audit | `reports` table, report dialog | In progress | TC-023.1 |
| REQ-24 | Save and compare 2 or 3 | Could | C1 Web Client | `shortlist`, compare table | In progress | TC-024.1 |
| REQ-25 | 8 photos, compressed, owner folder | Should | C1 Web Client, C3 Listing | `lib/images.ts`, Storage policies | In progress (web) | TC-025.1 |
| REQ-26 | Swipe, list, map with shared filters | Could | C1 Web Client | `swipe-deck.tsx`, `/list`, Leaflet map | In progress | TC-026.1 |
| REQ-27 | Live Google rating | Could | C1 Web Client, E4 Google | `/api/places/*`, `property_groups` | In progress | TC-027.1 |
| REQ-28 | "May be taken" after 10 days | Could | C3 Listing | `confirmed_at`, `freshness()` | In progress | TC-028.1 |
| REQ-29 | LLM suggested questions, capped | Could | C1 Web Client, E6 LLM provider | `/api/suggest`, `llm_usage` (TS §3.7) | Designed | TC-029.1 |
| NFR-01 | WCAG 2.1 AA, screen-reader task | Must | C1 Web Client | reduced motion, gesture alternatives; axe gate (T17) | In progress | TC-101.1, TC-101.2, TC-101.3 |
| NFR-02 | No email exposed without Share | Must | C6 Messaging, G1 Auth middleware | RLS, `get_contact` | In progress | TC-102.1, TC-102.2, TC-102.3 |
| NFR-03 | RLS everywhere; 28 checks pass | Must | G1 Auth middleware | RLS policies, `rls-checks.sql` | In progress | TC-103.1, TC-103.2, TC-103.3 |
| NFR-04 | Screening failure never publishes | Must | C4 Compliance Screener | trigger fails closed (TS §3.6) | Designed | TC-104.1, TC-104.2, TC-104.3 |
| NFR-05 | Rate limits, 20-listing cap, CAPTCHA | Should | G1 Auth middleware, C3 Listing | `allow()` limiter, listing trigger; CAPTCHA T22 | In progress | TC-105.1 |
| NFR-06 | Server-set names; no partial rows | Should | C3 Listing, C6 Messaging | BEFORE INSERT triggers | In progress | TC-106.1 |
| NFR-08 | LCP ≤ 2.5 s; filter ≤ 200 ms | Should | C5 Search & Match, C1 Web Client | thumbnails, client-side filtering | In progress | TC-108.1 |
| NFR-09 | 95% sign-in email in inbox ≤ 60 s | Should | C8 Notification | custom SMTP (T19) | Designed | TC-109.1 |
| NFR-10 | 4 of 5 testers succeed in 3 min | Should | C1 Web Client | class test (T18) | In progress | TC-110.1 |
| NFR-11 | ≥ 99% uptime, no idle pause | Should | G2 Configuration | Vercel + Supabase Pro (T26) | Designed | TC-111.1 |
| NFR-12 | No secrets in the bundle | Should | G2 Configuration | server-only keys; restricted Maps key (T24) | In progress | TC-112.1 |
| CON-01 | $0 now, ≤ about $25/month at launch | Constraint | G2 Configuration | free tiers, Google quota caps | In progress | TC-201.1 |
| CON-02 | Contact privacy, row access | Constraint | G1 Auth middleware, C6 Messaging | RLS, `get_contact` | In progress | TC-202.1 |
| CON-03 | Fair Housing Act, Ohio R.C. 4112 | Constraint | C4 Compliance Screener | TS §3.6, reports, wording review | Designed | TC-203.1 |
| CON-04 | WCAG 2.1 AA | Constraint | C1 Web Client | alternatives to gestures | In progress | TC-204.1 |
| CON-05 | Managed services only | Constraint | G2 Configuration | Vercel + Supabase | In progress | TC-205.1 |
| CON-06 | No UC SSO | Constraint | C2 Identity | email link + domain trigger | In progress | TC-206.1 |
| CON-07 | Three students, Apr 16, 2027 | Constraint | (plan) | [Tasklist.md](Tasklist.md) v2.0 | In progress | TC-207.1 |
| CON-08 | Authenticated email to UC Mail | Constraint | C8 Notification | custom SMTP, CAPTCHA (T19, T22) | Designed | TC-208.1 |
| CON-09 | Google and OSM terms | Constraint | C1 Web Client, E4/E5 | `no-store` routes, Place-ID-only column | In progress | TC-209.1 |

### 3.7 Readiness: the least certain part of the design

**Fair Housing screening (C4; REQ-05, NFR-04, CON-03)** is the least certain element. It is a Must requirement, it is not built, and two of its inputs are unknown: what the phrase list should contain (GQ-02, including Ohio's extra protected classes) and who at UC must approve it. A list that misses phrases exposes users to legal risk; a list that flags too much blocks honest listings. The test plan already sets the pass bar: 100% recall and at most 5% false positives on a labelled 100-description corpus (M-18), and 0 of 100 listings published under a fault (M-07).

**Plan to resolve it:**

| Step | Owner | Date |
|---|---|---|
| Draft phrase list v1 and the labelled corpus (40 flagged, 60 clean); review both with the advisor; ask who at UC signs off | Jovan | M4, 2026-12-04 |
| Build the screening trigger, the `held` status and the staff release RPC (T8, T23); run TC-005 and TC-104 in CI | Jovan, Danvanth | M6, 2027-02-05 |
| Go/no-go: if TC-005.3 misses its bar, launch with every new listing held for manual review rather than ship unscreened | Team with advisor | M8, 2027-03-12 |

Other open risks: delivery of sign-in email to UC Mail (T19, RK1), the accessibility audit (T17) and a member's spring co-op (RK2). See [Tasklist.md](Tasklist.md) §3.

## 4. Project Tasks and Timeline

Full task list: [Tasklist.md](Tasklist.md) v2.0 (re-baselined to the prototype). Baseline plan, PERT estimates, Gantt chart and risk register: [A8_Task_List_Milestones_Timeline_Effort.pdf](A8_Task_List_Milestones_Timeline_Effort.pdf) and [Planning/](Planning/).

| Milestone | Date | What is done |
|---|---|---|
| M4 Phase 1 done | 2026-12-04 | Phrase list v1 and corpus reviewed; unit tests for date match, distance, fit, fee split |
| M5 Spring re-baseline | 2027-01-15 | Re-balance tasks using real hours and spring co-op status |
| M6 Walking skeleton | 2027-02-05 | Screening trigger (T8), phone app on Supabase (T20), CAPTCHA (T22) |
| M7 Core flows end to end | 2027-02-26 | Staff review screen (T23); Playwright tests for all Must groups |
| M8 Feature complete | 2027-03-12 | CI and tests (T25), accessibility audit (T17); go/no-go on screening |
| M9 User tests done | 2027-03-26 | Class test of 5 students (T18), screen-reader sessions |
| M10 Release candidate | 2027-04-09 | Launch readiness (T26); full regression; `v1.0.0-rc` |
| M11 Expo demo | 2027-04-16 | Live demo |

| Member | Owns (open work) |
|---|---|
| Danvanth Vanganuri | Identity and security: T19 custom SMTP, T22 CAPTCHA and rate limits, T23 staff review screen, T24 key hardening |
| Jovan Jose Asker Fredy | Listings, search and screening; documents: T4 phrase list, T8 screening trigger, T18 class test, T21 transit data, T26 launch readiness |
| Mohamed Aidja | Screens, chat, quality: T17 accessibility, T20 phone app on Supabase, T25 CI and automated tests |

## 5. ABET Concerns Essay

Full essay: [ABET_Concerns_Essay.md](ABET_Concerns_Essay.md). It covers the economic, security and privacy, legal, ethical, social and accessibility, and safety concerns that shaped Roost, and records the team's use of AI tools. Each concern links to the constraint that enforces it (CON-01 to CON-09).

## 6. PPT Slideshow

Fall design presentation (Assignment 13): [JDM_Presentation_Final.pptx](Presentation/JDM_Presentation_Final.pptx) ([PDF](Presentation/JDM_Presentation_Final.pdf)), 10 slides plus 5 backup slides, with the speaker script in the notes. Speaker roles, timing and prepared answers are in the [Run_Sheet.md](Presentation/Run_Sheet.md).

| Slides | Speaker | Content |
|---|---|---|
| 1 to 4 | Jovan | Problem, team, overview, user stories and architecture |
| 5 to 7 | Danvanth | Constraints, progress, top risks |
| 8 to 10 | Mohamed | Milestones and owners, next goals, Expo demo plan |
| B1 to B5 | Question owner | Requirements, advisor log, verification, design changes, AI use |

## 7. Self-Assessment Essays

| Member | Essay |
|---|---|
| Danvanth Vanganuri | [essays/vanganuri_self_assessment.md](essays/vanganuri_self_assessment.md) |
| Jovan Jose Asker Fredy | [essays/joseaskerfredy_self_assessment.md](essays/joseaskerfredy_self_assessment.md) |
| Mohamed Aidja | [essays/aidja_self_assessment.md](essays/aidja_self_assessment.md) |

## 8. Professional Biographies

| Member | Biography | Co-op background |
|---|---|---|
| Danvanth Vanganuri | [Danvanth_Vanganuri_Biography.md](Danvanth_Vanganuri_Biography.md) | Software developer (Candle); IT/MIS co-op (Copeland) |
| Jovan Jose Asker Fredy | [Jovan_ProfessionalBio.md](Jovan_ProfessionalBio.md) | Advanced manufacturing engineering intern (Knorr-Bremse Bendix) |
| Mohamed Aidja | [Mohamed_Aidja_Biography.md](Mohamed_Aidja_Biography.md) | Software development intern, full-stack (BirthdayMessaging.io) |

## 9. Budget

**Expenses to date: none (/bin/zsh.00).** The team has bought nothing for the project.

**Donated items: none.** No hardware, software licenses or services have been donated.

**Free services in use** (no money changed hands, so these are not donations):

| Service | Plan | Cost |
|---|---|---|
| Vercel (web hosting, API routes) | Hobby | $0 |
| Supabase (Auth, Postgres, Realtime, Storage) | Free | $0 |
| Google Maps Platform (Places API, Maps JS) | Monthly free usage, with quota caps | $0 so far |
| OpenStreetMap (Nominatim, map tiles) | Free, under its usage policy | $0 |
| GitHub | Free | $0 |

**Expected spring cost** (CON-01): Supabase Pro at about $25 per month before the class test, so the database does not pause when idle (T26). Google usage stays within a daily quota with a budget alert (T24).

## 10. Appendix

### 10.1 References

1. Fair Housing Act, 42 U.S.C. §3604(c): discriminatory statements in housing advertisements.
2. Ohio Revised Code §4112.02(H): unlawful discriminatory practices in housing.
3. W3C, *Web Content Accessibility Guidelines (WCAG) 2.1*, 2018.
4. Supabase documentation: Auth, Row Level Security, Realtime, Storage, pg_cron. https://supabase.com/docs
5. Next.js 16 documentation. https://nextjs.org/docs
6. Google Maps Platform terms of service and Places API policies. https://cloud.google.com/maps-platform/terms
7. OpenStreetMap Foundation, Nominatim usage policy. https://operations.osmfoundation.org/policies/nominatim/
8. Deque, axe-core accessibility rules. https://github.com/dequelabs/axe-core

### 10.2 Repository links

| Repository | Purpose |
|---|---|
| https://github.com/JovanJose02/CS5001_SeniorCapstone | This design report and every course document |
| https://github.com/trivinity/roost-uc-sublease | Prototype source (web, phone, Supabase migrations, security notes) |
| https://roost-uc-sublease.vercel.app | Live web prototype |

### 10.3 Meeting notes

Advisor meetings and decisions: [Meeting_Notes.md](Meeting_Notes.md) (also summarised in TS §8).

### 10.4 Evidence of effort (45 hours per member)

Each member's weekly hours are in their design notebook. All three notebooks were reconstructed after the fact from commits and documents, with estimated hours; each entry is labelled. Every member is above 45 hours. The hours cross-check against the commit history below and the meeting notes.

| Member | Notebook | Total hours | Main commits and files |
|---|---|---|---|
| Danvanth Vanganuri | [notebooks/vanganuri_notebook.md](notebooks/vanganuri_notebook.md) | 79 (estimated; see notebook) | Prototype: all 25 commits in roost-uc-sublease, 2026-10-14 to 10-26 (Supabase backend, RLS, chat, maps, security pass). This repo: biography, project description, user stories, D0 data-flow diagrams (as `triv`) |
| Jovan Jose Asker Fredy | [notebooks/joseaskerfredy_notebook.md](notebooks/joseaskerfredy_notebook.md) | 86 (estimated; see notebook) | This repo: D1, D2 and figures, A8 plan, A9 RD and TS, A10 test plan, presentation deck, this report (10 commits, 2026-09-02 to 11-28) |
| Mohamed Aidja | [notebooks/aidja_notebook.md](notebooks/aidja_notebook.md) | 58 (estimated; see notebook) | This repo: biography, D0 High-Level Design PDF (as `MoeAdj`); test lead for the Test Plan and TS v2.0.1 |

Several team documents were committed by one member on behalf of the team (for example, the A10 test plan, whose cases were written by each component owner). The notebooks say who did what.
