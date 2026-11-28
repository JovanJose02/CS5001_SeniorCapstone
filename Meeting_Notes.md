# Meeting Notes

Team JDM (Danvanth Vanganuri, Jovan Jose Asker Fredy, Mohamed Aidja). Advisor: Giovani Abuaitah.

This file collects the meetings that are recorded in the project documents: [Technical_Specification.md](Technical_Specification.md) §8, the meeting prep sheet in the prototype repository (`roost-uc-sublease/docs/archive/advisor-meeting-2026-10-21.md`) and the written update (`docs/roost-advisor-update-2026-10-22.pdf`). Entries marked *(reconstructed)* were written on 2026-11-28 from those records, not on the day.

## Advisor meetings and decisions

### Advisor meeting 1 (date not recorded; before 2026-10-21) *(reconstructed)*

- **Attendees:** team and advisor.
- **Discussed:** the D2 design and the first prototype.
- **Advisor requests:**
  - replace neighborhoods with distance from UC and a map;
  - show the nearest shuttle and bus stop;
  - a fuller listing form;
  - a sublet fee after landlord consent, with a split;
  - amenity icons;
  - property companies' Google reviews;
  - open Roost to faculty, staff and grad students;
  - roommate rating scales with fit ranking and Show all;
  - photo compression;
  - 30-day chats;
  - move the backend to Supabase;
  - keep a weekly checklist.
- **Outcome:** REQ-01 (`@uc.edu`), REQ-17 to REQ-20, REQ-22, REQ-24 to REQ-27; stories US-06 to US-08; the backend change logged in TS §7.

### Advisor meeting 2: demo and questions (2026-10-21) *(reconstructed)*

- **Attendees:** team and advisor.
- **Discussed:**
  - the prototype demo (sign-in, Discover, filters, Show all, posting with photo compression, compare, the phone app);
  - 10 prepared questions: backend ownership, sign-in without SSO, the chat privacy model, transit data, what "distance" means, roommate wording and fairness, the LLM cap, landlord-consent proof, the test plan, the timeline.
- **Decisions:** priority order: distance search, the listing form and user preferences first, then encryption and image size.
- **Open items:** GQ-11 to GQ-15.

### Written progress update (2026-10-22)

- **Sent to:** the advisor.
- **Content:** status after the move to Supabase, the blocker that sign-in email only reaches team members, and next steps 1 to 8.
- **Outcome:** Tasklist tasks T19 to T27.

### Advisor decision: chat privacy (2026-10-25)

- **Decision:** encryption in transit and at rest, with 30-day retention, is enough. No end-to-end encryption. Server access is limited to authorized staff.
- **Outcome:** REQ-22; end-to-end encryption moved to the Won't list; GQ-13 narrowed to UC's retention rule.

### Review of the RD v2.0 and TS v2.0 drafts (pending)

- **Agenda (TS §8):**
  1. Should REQ-05 and NFR-04 stay Must while unbuilt?
  2. The CON-01 budget change.
  3. GQ-11 to GQ-15 and GQ-18.
  4. The provisional REQ-29 design.
- **Outcome:** to be logged as RD and TS v2.1.

## Team meetings

No team meeting minutes were kept in the repository this semester. Coordination happened in person, in class and in chat. Each member's design notebook records what they worked on each week. From spring 2027 the team will log every meeting here with this template:

| Date | Attendees | Decisions | Action items (owner, due) |
|---|---|---|---|
| | | | |
