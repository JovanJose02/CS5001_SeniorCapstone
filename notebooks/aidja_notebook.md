# Design Notebook: Mohamed Aidja

CS5001 Senior Design I, Fall 2026 · Team JDM (Danvanth Vanganuri, Jovan Jose Asker Fredy, Mohamed Aidja) · Advisor: Giovani Abuaitah · Project: Roost

**How this notebook was made.** I did not keep a weekly log during the semester. Every entry below is **reconstructed** (written 2026-12-02) from the commit history of this repository (as `MoeAdj`) and the team documents. **Hours are estimates**, not timed records. Each week runs Thursday to Wednesday, ending on that week's due date. From CS 5002 on, I will write an entry each week.

---

### Week 1 (Aug 27 to Sep 2): Biography *(reconstructed)*
- **Worked on:** drafted my professional biography (A1): the BirthdayMessaging.io co-op, CareerPilot and Ghost Workforce AI.
- **Decisions:** looked for a full-stack or AI project that solves a real problem.
- **Hours:** 3 (estimate)
- **Blocking:** no team yet.
- **Evidence:** committed in Week 2.

### Week 2 (Sep 3 to Sep 9): Team and topic *(reconstructed)*
- **Worked on:** joined Team JDM; committed my biography; helped choose the topic.
- **Decisions:** the verified UC sublease marketplace.
- **Hours:** 4 (estimate)
- **Blocking:** none.
- **Evidence:** biography (commit `0938538`, 2026-09-08), now [Mohamed_Aidja_Biography.md](../Mohamed_Aidja_Biography.md).

### Week 3 (Sep 10 to Sep 16): Constraints essay *(reconstructed)*
- **Worked on:** the team constraints essay; took on the legal section (Fair Housing).
- **Decisions:** none recorded.
- **Hours:** 4 (estimate)
- **Blocking:** which protected classes apply in Ohio.
- **Evidence:** Week 3 essay (Canvas).

### Week 4 (Sep 17 to Sep 23): User stories *(reconstructed)*
- **Worked on:** reviewed the user stories and use cases with the team.
- **Decisions:** kept the screen-reader story (US-04) scoped to search and message.
- **Hours:** 3 (estimate)
- **Blocking:** none.
- **Evidence:** [User_Stories.md](../User_Stories.md) v1.0.

### Week 5 (Sep 24 to Sep 30): Design D0 document *(reconstructed)*
- **Worked on:** assembled and wrote the D0 High-Level Design document: components C1 to C8, interfaces, data flows and the decision log.
- **Decisions:** the C1 to C8 component split that D1, D2 and the final report still use.
- **Hours:** 7 (estimate)
- **Blocking:** the email provider was unknown.
- **Evidence:** [D0_High_Level_Design.pdf](../D0_High_Level_Design.pdf) (commit `8fdb76d`, 2026-10-02).

### Week 6 (Oct 1 to Oct 7): Design D1 *(reconstructed; confirm)*
- **Worked on:** no dated record. Reviewed the D1 design with the team. *(Mohamed to confirm.)*
- **Decisions:** none recorded.
- **Hours:** 3 (estimate)
- **Blocking:** none recorded.
- **Evidence:** none.

### Week 7 (Oct 8 to Oct 14): Design D2 review *(reconstructed)*
- **Worked on:** the D2 self-audit: the error-code inconsistency (PR-S03, with Jovan) and the audit-row question (PR-S12).
- **Decisions:** one rule for validation errors across D0 and D1.
- **Hours:** 5 (estimate)
- **Blocking:** none.
- **Evidence:** [Peer_Review_Notes.md](../Peer_Review_Notes.md).

### Week 8 (Oct 15 to Oct 21): Advisor meetings *(reconstructed; confirm)*
- **Worked on:** advisor meetings on the prototype and the move to Supabase. *(Mohamed to confirm attendance and other work.)*
- **Decisions:** none recorded.
- **Hours:** 3 (estimate)
- **Blocking:** none recorded.
- **Evidence:** [Meeting_Notes.md](../Meeting_Notes.md).

### Week 9 (Oct 22 to Oct 28): Requirements review *(reconstructed; confirm)*
- **Worked on:** reviewed the Requirements Document and Technical Specification v2.0 drafts. *(Mohamed to confirm.)*
- **Decisions:** none recorded.
- **Hours:** 3 (estimate)
- **Blocking:** none recorded.
- **Evidence:** none dated.

### Week 10 (Oct 29 to Nov 4): Test lead *(reconstructed)*
- **Worked on:**
  - test lead for the Test and Validation Plan;
  - wrote the C6 Messaging cases (TC-008, TC-021 to TC-023) and the cross-cutting cases (TC-101 to TC-103, TC-110, TC-111);
  - the test environment, pass/fail rules, schedule and Definition of Done;
  - Technical Specification v2.0.1.
- **Decisions:**
  - test IDs kept as groups with numbered cases, which closed GQ-10;
  - Could requirements covered only by an M10 smoke pass;
  - a negative control that must fail CI when a table lacks RLS (TC-103.2).
- **Hours:** 10 (estimate)
- **Blocking:** the accessibility audit (T17) and the uptime monitor (T26) are not built, so those cases are Blocked.
- **Evidence:** [Test_Plan.md](../Test_Plan.md) v1.0 (test lead: Mohamed); TS v2.0.1 change log.

### Week 11 (Nov 5 to Nov 11) *(reconstructed; confirm)*
- **Worked on:** no dated record. *(Mohamed to confirm.)*
- **Decisions:** none recorded.
- **Hours:** 2 (estimate)
- **Blocking:** none recorded.
- **Evidence:** none.

### Week 12 (Nov 12 to Nov 18): Presentation draft *(reconstructed)*
- **Worked on:** content for the milestones, next goals and Expo demo slides (8 to 10).
- **Decisions:** a five-step Expo demo, with a recorded fallback run.
- **Hours:** 3 (estimate)
- **Blocking:** none.
- **Evidence:** presentation draft (2026-11-18).

### Week 13 (Nov 19 to Nov 25): Fall presentation *(reconstructed)*
- **Worked on:** presented slides 8 to 10 and opened Q&A; timekeeper for slides 1 to 7; owned Q&A questions Q6, Q7 and Q12 (encryption, accessibility testing, the phone app).
- **Decisions:** none recorded.
- **Hours:** 5 (estimate)
- **Blocking:** none.
- **Evidence:** [Presentation/Run_Sheet.md](../Presentation/Run_Sheet.md).

### Week 14 (Nov 26 to Dec 2): Final report *(reconstructed)*
- **Worked on:** reviewed the final design report and the new test cases in Test Plan v1.1; this notebook and my self-assessment essay.
- **Decisions:** none recorded.
- **Hours:** 3 (estimate)
- **Blocking:** none.
- **Evidence:** commit tagged `cs5001-final`.

---

**Total hours (Weeks 1–14): 58 (estimated).**

**Summary.** My main contributions this semester were the D0 High-Level Design, which set the component structure the whole project still uses, and the test plan, where I was test lead and wrote the messaging, privacy, access-control and accessibility cases. I also presented the milestones and the Expo demo plan. Next semester I own quality and the user-facing parts: CI with automated tests (T25), the accessibility audit with NVDA and VoiceOver (T17), and moving the phone app onto Supabase (T20). I will log my hours weekly so that this record does not have to be reconstructed.
