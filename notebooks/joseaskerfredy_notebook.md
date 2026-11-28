# Design Notebook: Jovan Jose Asker Fredy

CS5001 Senior Design I, Fall 2026 · Team JDM (Danvanth Vanganuri, Jovan Jose Asker Fredy, Mohamed Aidja) · Advisor: Giovani Abuaitah · Project: Roost

**How this notebook was made.** I did not keep a weekly log during the semester. Every entry below is **reconstructed** (written 2026-11-28) from the commit history of this repository and the prototype repository, file dates, and the documents themselves. **Hours are estimates**, not timed records. Each week runs Thursday to Wednesday, ending on that week's due date. Evidence links point to the commits or files that support each entry. From CS 5002 on, I will write an entry each week.

---

### Week 1 (Aug 27 to Sep 2): Repository and biography *(reconstructed)*
- **Worked on:** created the course repository and README; wrote my professional biography (A1).
- **Decisions:** aimed for an applied-AI, full-stack project where an LLM does real work inside a well-engineered system.
- **Hours:** 3 (estimate)
- **Blocking:** no team or topic yet.
- **Evidence:** commits `afc4fa6`, `59da041`, `e8bc388`, `f0a4edd` (2026-09-02).

### Week 2 (Sep 3 to Sep 9): Team and topic *(reconstructed)*
- **Worked on:** formed Team JDM with Danvanth and Mohamed; compared topic ideas; helped write the project description (uploaded by Danvanth).
- **Decisions:** a sublease marketplace limited to verified UC email addresses, aimed at students leaving for co-op.
- **Hours:** 4 (estimate)
- **Blocking:** none.
- **Evidence:** `Project-Description.md` (commits `7e51ada`, `d057488`, 2026-09-09).

### Week 3 (Sep 10 to Sep 16): Constraints essay *(reconstructed)*
- **Worked on:** the team constraints essay: economic, professional, ethical and security sections.
- **Decisions:** free managed tiers (Supabase/Vercel) instead of self-hosting; no paid placement; price, dates and address required up front.
- **Hours:** 4 (estimate)
- **Blocking:** the legal section was not written yet; Fair Housing turned out to be the real legal issue.
- **Evidence:** Week 3 essay (Canvas); superseded by [ABET_Concerns_Essay.md](../ABET_Concerns_Essay.md).

### Week 4 (Sep 17 to Sep 23): User stories *(reconstructed)*
- **Worked on:** user stories US-01 to US-05, use cases UC-01 and UC-02, acceptance criteria, and the INVEST check.
- **Decisions:** split UC-only access (US-01) from search (US-02); rewrote "date picker" as the need for whole-term coverage; deleted the map-view story as a UI wish.
- **Hours:** 4 (estimate)
- **Blocking:** none.
- **Evidence:** [User_Stories.md](../User_Stories.md) v1.0 (commit `15c6aaf`, 2026-09-28).

### Week 5 (Sep 24 to Sep 30): Design D0 *(reconstructed)*
- **Worked on:** D0 high-level design with the team: block diagram, four data flows, decision log.
- **Decisions:** a modular monolith with an outbox; whole-range date match (D-06); a UC-domain email link instead of SSO (D-02).
- **Hours:** 5 (estimate)
- **Blocking:** no email provider chosen.
- **Evidence:** [D0_High_Level_Design.pdf](../D0_High_Level_Design.pdf) (commit `8fdb76d`); drawio files (commit `fe3bbbf`).

### Week 6 (Oct 1 to Oct 7): Design D1 *(reconstructed)*
- **Worked on:** D1 detailed design for C3 Listing and C5 Search & Match (endpoints, Algorithm A, data model).
- **Decisions:** a GiST index for date search; a 30 s outbox poll (later found to be too slow).
- **Hours:** 7 (estimate)
- **Blocking:** none.
- **Evidence:** [D1_Detailed_Design.pdf](../D1_Detailed_Design.pdf) (commit `6e9811e`, 2026-10-13).

### Week 7 (Oct 8 to Oct 14): Design D2 and self-audit *(reconstructed)*
- **Worked on:** D2: 8 Graphviz figures, the build scripts, the error-path and state diagrams, and the PR-S01 to PR-S12 self-audit.
- **Decisions:** 5 s outbox poll (PR-S01); per-consumer outbox rows (PR-S02); one error-code rule (PR-S03); added GET /listings/{id} and /mine (PR-S11).
- **Hours:** 10 (estimate)
- **Blocking:** email provider (PR-S08) and phrase-list content (PR-S10) were still unknown.
- **Evidence:** [D2_Detailed_Design.pdf](../D2_Detailed_Design.pdf), [D2_source/](../D2_source/), [Peer_Review_Notes.md](../Peer_Review_Notes.md) (commit `baf3e67`).

### Week 8 (Oct 15 to Oct 21): Advisor meetings, A8 plan *(reconstructed)*
- **Worked on:**
  - advisor meeting 1 and the 2026-10-21 demo meeting;
  - the A8 plan: task list, PERT estimates, Gantt chart, effort matrix and risk register (`Planning/plan.py`).
- **Decisions:** accepted the advisor's move to Supabase. Danvanth's prototype now carried the design forward.
- **Hours:** 7 (estimate)
- **Blocking:** the documents described a custom backend that the prototype no longer used.
- **Evidence:** [Planning/](../Planning/), [Meeting_Notes.md](../Meeting_Notes.md); prototype commits `449f9a5` to `ae76e57`.

### Week 9 (Oct 22 to Oct 28): Requirements and technical spec v2.0 *(reconstructed)*
- **Worked on:**
  - wrote Requirements Document v2.0 and Technical Specification v2.0, realigned to the prototype;
  - re-baselined Tasklist v2.0;
  - updated the user stories to v2.0;
  - committed A8 and D2.
- **Decisions:**
  - withdrew property-manager approval (REQ-11 to REQ-14) in favour of landlord consent (REQ-20);
  - kept REQ-05 and NFR-04 (screening) as Must although unbuilt;
  - IDs never reused;
  - mapped every D2 component to the prototype (TS §2.1).
- **Hours:** 12 (estimate)
- **Blocking:** advisor answers to GQ-11 to GQ-15; meeting 1's date was not recorded.
- **Evidence:** commits `d88f04a`, `d19d017` (2026-10-27/28).

### Week 10 (Oct 29 to Nov 4): Test and validation plan *(reconstructed)*
- **Worked on:**
  - test cases for C3 Listing, C4 Screening and C5 Search;
  - the success metrics and the experiment table;
  - assembled and committed the plan (Mohamed was test lead).
- **Decisions:** test IDs kept as groups with numbered cases (GQ-10); measurable thresholds for every metric; Blocked status for cases that depend on unbuilt work.
- **Hours:** 8 (estimate)
- **Blocking:** screening is not built, so its cases are Blocked (T8).
- **Evidence:** [Test_Plan.md](../Test_Plan.md) v1.0 (commit `61f8a7f`, 2026-11-04).

### Week 11 (Nov 5 to Nov 11) *(reconstructed)*
- **Worked on:** no commits or dated files from this week. Light week: reviewed the test plan and began outlining the presentation.
- **Decisions:** none recorded.
- **Hours:** 2 (estimate)
- **Blocking:** none recorded.
- **Evidence:** none.

### Week 12 (Nov 12 to Nov 18): Presentation draft *(reconstructed)*
- **Worked on:** first draft of the fall design presentation.
- **Decisions:** structure: problem, team, overview, stories and architecture, then constraints, progress, risks, milestones, goals, Expo demo.
- **Hours:** 5 (estimate)
- **Blocking:** none.
- **Evidence:** `Roost_Presentation_Draft.pptx` (file date 2026-11-18).

### Week 13 (Nov 19 to Nov 25): Final deck and presentation *(reconstructed)*
- **Worked on:** final deck (10 slides plus 5 backups) and the run sheet; presented slides 1 to 4.
- **Decisions:**
  - speaking split Jovan 1–4, Danvanth 5–7, Mohamed 8–10;
  - a 9:20 talk with a 0:40 buffer;
  - prepared answers Q1 to Q13;
  - an AI-use backup slide.
- **Hours:** 7 (estimate)
- **Blocking:** no timed rehearsal was logged.
- **Evidence:** [Presentation/](../Presentation/) (files dated 2026-11-24).

### Week 14 (Nov 26 to Dec 2): Final design report *(reconstructed)*
- **Worked on:**
  - reconciled IDs across the RD, TS and test plan: TS v2.0.2 and Test Plan v1.1, with 17 new cases;
  - redrew Figures 1 to 3 to match the Supabase design;
  - the README report with the traceability matrix (0 orphans);
  - the ABET essay, the meeting notes, this notebook and my self-assessment essay.
- **Decisions:** gave REQ-29 a provisional design rather than leave it orphaned; kept D0 to D2 as historical records instead of linking them as current.
- **Hours:** 8 (estimate)
- **Blocking:** teammates' notebooks and essays; the signed advisor form.
- **Evidence:** commit tagged `cs5001-final`.

---

**Total hours (Weeks 1–14): 86 (estimated).**

**Summary.** My work this semester was mostly the design record: user stories, D1 and D2, the A8 plan, the requirements and technical specification, the test plan, the presentation, and this final report. The biggest turn came in Week 8. The advisor moved us to Supabase and Danvanth built the prototype in two weeks, which made much of my D2 backend design obsolete. Instead of defending it, I spent Week 9 realigning every document to what was built, and I kept the earlier designs as a record. Next semester I own the riskiest open piece, Fair Housing screening (phrase list by Dec 4, trigger by Feb 5), along with the class test, transit data and launch readiness. I will log hours weekly instead of reconstructing them.
