# Design Notebook: Danvanth Vanganuri

CS5001 Senior Design I, Fall 2026 · Team JDM (Danvanth Vanganuri, Jovan Jose Asker Fredy, Mohamed Aidja) · Advisor: Giovani Abuaitah · Project: Roost

**How this notebook was made.** I did not keep a weekly log during the semester. Every entry below is **reconstructed** (written 2026-12-02) from the commit history of this repository (as `triv`), the prototype repository [roost-uc-sublease](https://github.com/trivinity/roost-uc-sublease) (as `trivinity`), and the team documents. **Hours are estimates**, not timed records. Each week runs Thursday to Wednesday, ending on that week's due date. From CS 5002 on, I will write an entry each week.

---

### Week 1 (Aug 27 to Sep 2): Biography *(reconstructed)*
- **Worked on:** my professional biography (A1): co-ops at Candle and Copeland, and my agency work (YCK LLC).
- **Decisions:** looked for an applied-AI project with real production engineering.
- **Hours:** 3 (estimate)
- **Blocking:** no team yet.
- **Evidence:** [Danvanth_Vanganuri_Biography.md](../Danvanth_Vanganuri_Biography.md) (commit `2c1cc8c`, 2026-09-03).

### Week 2 (Sep 3 to Sep 9): Team and project description *(reconstructed)*
- **Worked on:** formed Team JDM; wrote and uploaded the project description.
- **Decisions:** a sublease marketplace for UC limited to verified UC email addresses.
- **Hours:** 5 (estimate)
- **Blocking:** none.
- **Evidence:** [Project-Description.md](../Project-Description.md) (commits `7e51ada`, `b02cc18`, `d057488`, 2026-09-09).

### Week 3 (Sep 10 to Sep 16): Constraints essay *(reconstructed)*
- **Worked on:** the team constraints essay with Jovan and Mohamed.
- **Decisions:** build on Supabase and Vercel free tiers instead of self-hosting.
- **Hours:** 4 (estimate)
- **Blocking:** none.
- **Evidence:** Week 3 essay (Canvas).

### Week 4 (Sep 17 to Sep 23): User stories *(reconstructed)*
- **Worked on:** the user stories, use cases and acceptance criteria with the team; uploaded the file.
- **Decisions:** UC-only access as its own story (US-01).
- **Hours:** 4 (estimate)
- **Blocking:** none.
- **Evidence:** [User_Stories.md](../User_Stories.md) v1.0 (commit `15c6aaf`, 2026-09-28).

### Week 5 (Sep 24 to Sep 30): Design D0 diagrams *(reconstructed)*
- **Worked on:** the D0 block diagram and data flows 1 to 4 in draw.io (verify account, publish/hold/review, search and message, approve subleaser).
- **Decisions:** a UC-domain email link in place of SSO (D-02).
- **Hours:** 5 (estimate)
- **Blocking:** no email provider chosen.
- **Evidence:** `D0_*.drawio` (commit `fe3bbbf`, 2026-10-03).

### Week 6 (Oct 1 to Oct 7): Design D1 *(reconstructed; confirm)*
- **Worked on:** no dated record. Took part in the D1 review with the team. *(Danvanth to confirm.)*
- **Decisions:** none recorded.
- **Hours:** 3 (estimate)
- **Blocking:** none recorded.
- **Evidence:** none.

### Week 7 (Oct 8 to Oct 14): First prototype *(reconstructed)*
- **Worked on:**
  - built the first Roost web demo with a promo video and deployed it to Vercel;
  - added the Expo phone app;
  - added distance search, the map, icon amenities, the fee split and roommate matching;
  - ported them to the phone app (partial).
- **Decisions:**
  - prototype the advisor's requests in the browser first (local data) to show them quickly;
  - Next.js for web and Expo for phone, with shared logic.
- **Hours:** 12 (estimate)
- **Blocking:** no shared backend, so each browser held its own data.
- **Evidence:** prototype commits `ca0af72` to `64358e2` (2026-10-14).

### Week 8 (Oct 15 to Oct 21): Move to Supabase *(reconstructed)*
- **Worked on:**
  - moved the web app onto Supabase: accounts, shared listings, photos, live chat;
  - photo upload with automatic compression;
  - live Google ratings and a quick-pick list of property companies;
  - a map fix and a UI polish pass;
  - the Supabase email templates;
  - the advisor meeting prep sheet and status report, and the demo at the 2026-10-21 meeting.
- **Decisions:**
  - Supabase Auth email sign-in with a database trigger that rejects non-UC addresses;
  - RLS on every table;
  - a Gmail SMTP option until we have a domain.
- **Hours:** 14 (estimate)
- **Blocking:** Supabase's built-in email reaches only team members, so others cannot sign in.
- **Evidence:** prototype commits `17ea4dc` to `70cef6d` (2026-10-21); `docs/roost-status-2026-10-21.pdf`, `docs/archive/advisor-meeting-2026-10-21.md`.

### Week 9 (Oct 22 to Oct 28): Advisor update, sign-in and security pass *(reconstructed)*
- **Worked on:**
  - wrote the 2026-10-22 written update to the advisor;
  - switched sign-in from a 6-digit code to an emailed link;
  - added the advisor's password review account;
  - upgraded Next.js to fix critical security advisories;
  - real UC shuttle stops checked against TripShot, and the Google stop map;
  - a security test pass: locked down address lookup, added security headers;
  - wrote the security notes; tidied the repository.
- **Decisions:**
  - emailed link over code;
  - an unrestricted browser Maps key accepted for the team-only demo, to be restricted before launch (T24).
- **Hours:** 12 (estimate)
- **Blocking:** email delivery to `@mail.uc.edu` (became T19).
- **Evidence:** prototype commits `f86286e` to `71d351b` (2026-10-25/26); `docs/roost-advisor-update-2026-10-22.pdf`, `docs/SECURITY_TEST.md`.

### Week 10 (Oct 29 to Nov 4): Test plan, identity cases *(reconstructed)*
- **Worked on:** test cases for C2 Identity and access: TC-001 to TC-003, TC-105, TC-109, TC-112.
- **Decisions:** test sign-in against Mailpit locally; spoofed-domain and allowlist edge cases; the 19-of-20 inbox bar for NFR-09.
- **Hours:** 5 (estimate)
- **Blocking:** custom SMTP is not set up, so TC-109 is Blocked.
- **Evidence:** [Test_Plan.md](../Test_Plan.md) §4.1 (owner: Danvanth).

### Week 11 (Nov 5 to Nov 11) *(reconstructed; confirm)*
- **Worked on:** no dated record. *(Danvanth to confirm.)*
- **Decisions:** none recorded.
- **Hours:** 2 (estimate)
- **Blocking:** none recorded.
- **Evidence:** none.

### Week 12 (Nov 12 to Nov 18): Presentation draft *(reconstructed)*
- **Worked on:** content for the constraints, progress and risks slides (5 to 7).
- **Decisions:** lead the risks section with sign-in email (RK1, RK12).
- **Hours:** 3 (estimate)
- **Blocking:** none.
- **Evidence:** presentation draft (2026-11-18).

### Week 13 (Nov 19 to Nov 25): Fall presentation *(reconstructed)*
- **Worked on:** presented slides 5 to 7; owned Q&A questions Q2, Q3, Q9 and Q10 (UC verification, junk mail, cost, data rules).
- **Decisions:** none recorded.
- **Hours:** 4 (estimate)
- **Blocking:** none.
- **Evidence:** [Presentation/Run_Sheet.md](../Presentation/Run_Sheet.md).

### Week 14 (Nov 26 to Dec 2): Final report *(reconstructed)*
- **Worked on:** reviewed the final design report; this notebook and my self-assessment essay.
- **Decisions:** none recorded.
- **Hours:** 3 (estimate)
- **Blocking:** none.
- **Evidence:** commit tagged `cs5001-final`.

---

**Total hours (Weeks 1–14): 79 (estimated).**

**Summary.** I spent the first half of the semester on the shared design work (project description, user stories, the D0 diagrams). From Week 7 I built the Roost prototype: the web and phone apps, the move to Supabase, sign-in, chat, photos, maps and a security pass, in 25 commits over two weeks. The decision that mattered most was following the advisor's push to Supabase, which put the access rules in the database and let a three-person team ship a working product. My open work next semester is identity and security: custom SMTP so any UC inbox gets sign-in links (T19), CAPTCHA and rate limits (T22), the staff review screen (T23) and key hardening (T24). I will log my hours weekly.
