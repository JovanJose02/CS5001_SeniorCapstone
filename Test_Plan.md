# Test and Validation Plan

| Item | Detail |
|---|---|
| Project | Roost, a verified student sublease marketplace for UC |
| Course | CS5001 Senior Design I, Assignment 10 (Week 10): Test and Validation Plan Draft |
| Team members | Danvanth Vanganuri, Jovan Jose Asker Fredy, Mohamed Aidja (Team JDM) |
| Test lead (owns this document) | Mohamed Aidja. Each component owner wrote the cases for their component (§4). |
| Document version | 1.1 (2026-11-28) |
| Traces to | [Requirements_Document.md](Requirements_Document.md) v2.0 and [Technical_Specification.md](Technical_Specification.md) v2.0 (§6 traceability matrix). All REQ, NFR, CON and glossary terms have the meanings given there. |
| System under test | [roost-uc-sublease](https://github.com/trivinity/roost-uc-sublease) from commit `71d351b`; each test run records the commit it ran against. |
| Executed in | CS 5002, Spring 2027 (schedule in §7) |

**Version history.** 1.0 draft (2026-11-04): first issue, 59 cases. 1.1 (2026-11-28): final-report reconciliation. Adds §4.6 (one smoke case for each Could requirement and for REQ-29) and §4.7 (one inspection case for each constraint CON-01 to CON-09), so that every requirement ID in TS v2.0.2 §6 has at least one written case. The existing cases are unchanged. Now 76 cases.

**Test case numbering.** TS §6 reserves one test ID per requirement: REQ-nn → TC-0nn, NFR-nn → TC-1nn (GQ-10). This plan keeps those IDs as **groups** and numbers the cases inside each group: TC-004.1, TC-004.2, and so on. No ID was renumbered. The change is logged in TS v2.0.1 and closes GQ-10.

---

## 1. Scope

### 1.1 In scope this cycle

**Major requirements** get at least 3 cases each, with at least one edge or failure case. They are every Must requirement, plus REQ-21 and REQ-22 because they touch privacy and data deletion.

| Component (TS §2.1) | Owner | Requirements tested | Cases |
|---|---|---|---|
| C2 Identity, G1 Auth (Supabase Auth, `handle_new_user`, `requireUser()`, RLS) | Danvanth | REQ-01, REQ-02, REQ-03 (major); NFR-05, NFR-09, NFR-12 | §4.1 |
| C3 Listing (`listings` table, CHECKs, triggers, Storage) | Jovan | REQ-04, REQ-06, REQ-20 (major); REQ-10, REQ-25, NFR-06 | §4.2 |
| C4 Compliance Screener (designed trigger, TS §3.6) | Jovan | REQ-05, NFR-04 (major, **Blocked** until T8); REQ-09 (Blocked until T23) | §4.2 |
| C5 Search & Match (`filterListings()`, `rankByFit()`, `lib/geo.ts`) | Jovan | REQ-07 (major); REQ-17, REQ-19; NFR-08 | §4.3 |
| C6 Messaging (`threads`, `messages`, Realtime, `share_contact`, `get_contact`, pg_cron) | Mohamed | REQ-08, REQ-21, REQ-22 (major); REQ-23 | §4.4 |
| Cross-cutting (whole web client and database) | Mohamed | NFR-01, NFR-02, NFR-03 (major); NFR-10, NFR-11 | §4.5 |

The web app is the system under test. The phone app is tested only after T20 moves it onto Supabase (M6). Before that it runs on local demo data, so passing tests there would prove nothing.

### 1.2 Out of scope this cycle

| Item | Reason |
|---|---|
| Won't items (RD §7.3): manager approval (REQ-11 to REQ-14, withdrawn), end-to-end encrypted chat, UC SSO, payments and e-signature, protected-characteristic filters, app-store release, live shuttle arrivals, Google review text, landlord accounts | Not in release 1.0, so there is nothing to test. Reopening one needs a story, a change-log entry and new cases here. |
| NFR-07 (withdrawn) | It became CON-01. |
| Full coverage of the Could requirements REQ-15, REQ-16, REQ-18, REQ-24, REQ-26, REQ-27, REQ-28 | Low risk, and the release passes without them (RD §7). Each has one smoke case in §4.6, run once at M10 (§7). A failure there is logged as a Sev-3 defect, and the plan can still pass. |
| REQ-29 (LLM suggested questions) | The design is provisional (TS §3.7) until the advisor answers GQ-15. TC-029.1 in §4.6 is Blocked until T27; more cases are added when T27 starts. |
| Automated tests of CON-01 to CON-09 | Constraints are verified by the inspection and analysis cases in §4.7 at the project sign-off (§8.2). CON-02, CON-03 and CON-04 are also tested through NFR-02, REQ-05 and NFR-01. |
| Known limitation: straight-line distance (A-03) | REQ-17 is tested against straight-line distance only. Driving or transit time is GQ-11. |
| Known limitation: sample Metro bus stops | REQ-18 stop data is fake until T21. |
| Known limitation: in-memory rate limiter | The limiter counts per Vercel serverless instance, so NFR-05 is tested against one warm instance. A global limit is not claimed. |
| Third-party components we use but do not retest: Supabase Auth token signing and link generation, Postgres, the Realtime transport, Vercel hosting, Nominatim and Google Places data accuracy, Leaflet and OpenStreetMap tiles, Expo Go, the browsers | They are maintained and tested by their vendors. We test **our contract** with each one: our configuration, the codes in TS §3.1, and our error handling when they fail. |

## 2. Verification and Validation Strategy

**Verification** (are we building the product right, against the spec) is done by the team against RD v2.0. It covers every requirement with a numeric or yes/no condition: REQ-01 to REQ-08, REQ-10, REQ-17, REQ-20 to REQ-23, REQ-25, NFR-02 to NFR-06, NFR-08, NFR-09, NFR-11 and NFR-12. These run as automated unit, integration and end-to-end tests, plus the timed and inbox checks in §3.

**Validation** (are we building the right product for the stakeholders) is done by people outside the build:

| Requirement | Who validates | Question being answered |
|---|---|---|
| NFR-10, REQ-07, REQ-08 | 5 first-time UC students in the class test (M9) | Can a real seeker find a whole-term room and contact the host without help? |
| NFR-01 | One NVDA tester and one VoiceOver tester (hidden accessibility stakeholder) | Is search-and-message usable without sight? |
| REQ-05, REQ-09 | Advisor; phrase list checked against Fair Housing guidance (GQ-02) | Does the list catch real discriminatory language without blocking normal listings? |
| REQ-19 | Advisor (GQ-12) | Are the roommate scales and wording fair and useful? |
| REQ-20 | Advisor (GQ-14) | Is a consent checkbox enough to protect the landlord stakeholder? |
| REQ-17 | Advisor (GQ-11) | Is straight-line distance what students mean by "close to campus"? |
| REQ-22, REQ-21 | Advisor; UC policy contact (GQ-13) | Do 30-day deletion and opt-in sharing meet UC's retention and privacy expectations? |

**Test pyramid**

| Layer | Tool | Approx. count | Coverage focus |
|---|---|---|---|
| Unit | Vitest | 60 | Pure functions: `filterListings()` whole-range match, `rankByFit()`, distance, fee-split math, `freshness()`, image resizing, phrase normalization |
| Integration (database and API) | `supabase/tests/rls-checks.sql` (28 exist) plus new SQL checks; Vitest against the 3 API routes | 70 | RLS on each table, CHECK constraints, triggers, RPCs, error codes in TS §3.1, rate limits |
| System (end to end) | Playwright on Chromium, WebKit and Firefox; @axe-core/playwright | 25 | AC-01.x and AC-03.x flows through the real UI; accessibility scan of every route |
| Acceptance (manual) | Class test, screen-reader sessions, inbox test, uptime monitor | 6 sessions | NFR-01, NFR-09, NFR-10, NFR-11; advisor validation items above |

**Measured experiments.** Roost has no hardware or sensors. Four parts behave like measurements, so we state the variables, metrics, tolerance and trials:

| Experiment | Independent variable | Metric | Tolerance | Trials |
|---|---|---|---|---|
| Fair Housing screening (REQ-05) | Description text from a labelled corpus | Recall on flagged texts; false-positive rate on clean texts | Recall 100%; false positives ≤ 5% | 40 flagged + 60 clean descriptions, one run per phrase-list version |
| Fit score (REQ-19) | Seeker and household preference vectors | Absolute difference from a hand-computed score | ≤ 0.5 points | 30 vector pairs, including identical and opposite |
| Timing (REQ-06, REQ-08, NFR-08, NFR-09) | Network profile (wired vs. Lighthouse 4G) | Seconds or milliseconds from action to result | Thresholds in §3 | 10 to 20 trials each, as listed in §3 |
| Distance (REQ-17) | Listing coordinates | Miles vs. a haversine reference | ± 0.05 mi | 20 known addresses |

## 3. Measurable Success Criteria

| # | Area | Metric | Target threshold | How it is measured | Req ID |
|---|---|---|---|---|---|
| M-01 | Performance | Time from a successful post to the listing showing for another user | ≤ 60 s in 10 of 10 trials | Playwright: two browser contexts; the timer runs from the 201 response to the card appearing | REQ-06 |
| M-02 | Performance | Chat message delivery latency | ≤ 2 s at p95 over 20 messages | Playwright: send time vs. the time the message appears in the other context | REQ-08 |
| M-03 | Performance | Discover Largest Contentful Paint | ≤ 2.5 s at p75 (7th of 9 sorted runs) | Lighthouse 12 mobile preset (Moto G Power, slow 4G), 9 runs, 200 seeded listings | NFR-08 |
| M-04 | Performance | Filter change to updated results | ≤ 200 ms in 20 of 20 trials | `performance.now()` around the filter change, 200 listings, 4× CPU throttle | NFR-08 |
| M-05 | Performance | Sign-in email arrives in the inbox (not junk) | ≥ 19 of 20 within 60 s | 20 requests spread over 3 real `@mail.uc.edu` inboxes; the timestamp is read from the message header | NFR-09 |
| M-06 | Reliability | Uptime | ≥ 99% of 5-minute checks return 200 (≥ 1,996 of 2,016) over 7 days | External uptime monitor on `/` and one REST read | NFR-11 |
| M-07 | Reliability | Listings made active while screening is faulty | 0 of 100 | Fault-injection script (TC-104.3) | NFR-04 |
| M-08 | Reliability | Partial rows after failed inserts | 0 orphan threads, messages or listings | SQL orphan query after TC-106.1 | NFR-06 |
| M-09 | Reliability | Chat messages older than 30 days that still exist | 0 messages older than 31 days in the pilot | Daily SQL count; `cron.job_run_details` shows 7 of 7 successful runs | REQ-22 |
| M-10 | Security | RLS checks passing; tables without RLS | 28 of 28 (or every check that exists) pass; 0 tables without RLS | `rls-checks.sql` in CI; `pg_tables.rowsecurity` query | NFR-03 |
| M-11 | Security | Other users' emails in API responses before Share | 0 occurrences | A HAR capture of a full seeker session, searched for every seeded email | NFR-02 |
| M-12 | Security | Secrets in the shipped JavaScript | 0 matches | Scan of `.next/static` for the secret key, the service-role key and the Places key | NFR-12 |
| M-13 | Security | Rate limit enforcement | Request 31 of 31 to geocode (21 of 21 to search, 61 of 61 to rating) within 60 s returns 429 | Vitest loop against one warm instance | NFR-05 |
| M-14 | Usability | Testers who find a matching listing and message its host within 3 min, without help | ≥ 4 of 5 | Class test, timed screen recording | NFR-10 |
| M-15 | Usability | Accessibility violations | 0 serious or critical on every route | @axe-core/playwright, WCAG 2.1 AA tags | NFR-01 |
| M-16 | Usability | Screen-reader task completion | 2 of 2 (NVDA, VoiceOver), keyboard only | Moderated session with a task log | NFR-01 |
| M-17 | Accuracy | Whole-range date match | 100% correct on a 30-row boundary table | Vitest table test of `filterListings()` | REQ-07 |
| M-18 | Accuracy | Screening recall and false positives | Recall 100%; false positives ≤ 5% | Labelled corpus (§2) | REQ-05 |
| M-19 | Accuracy | Fit score error; poor-fit cut | ≤ 0.5 points; every score < 55 is hidden | Vitest against hand-computed values | REQ-19 |
| M-20 | Accuracy | Distance error | ± 0.05 mi | Vitest against a haversine reference | REQ-17 |
| M-21 | Accuracy | Fee split | Host part + seeker part = fee, exactly, in dollars | Vitest: every fee 0 to 300 × split 0 to 100 | REQ-20 |

## 4. Test Cases

**Shared fixtures** (seeded by `supabase/seed/test.sql`, §5.3). Users: **H1** `qa.host@mail.uc.edu` (host), **S1** `qa.seeker1@mail.uc.edu`, **S2** `qa.seeker2@mail.uc.edu`, **ST** staff (`qa.staff@uc.edu`, staff role), **AN** anonymous (publishable key only). Listings owned by H1: **L-A** active, 2027-01-01 to 2027-05-01; **L-B** active, 2027-01-15 to 2027-05-01; **L-R** rented; **L-X** removed. **T1** is an S1–H1 thread on L-A. "Act as X" means a PostgREST call with X's JWT (§5.4). Every status below is **Not Run**, because this plan comes before execution. Cases that depend on unbuilt work are **Blocked** with the task that unblocks them.

### 4.1 C2 Identity and access (owner: Danvanth)

| ID | Description | Steps | Expected Result | Status |
|---|---|---|---|---|
| TC-001.1 | UC and `@uc.edu` addresses are accepted (REQ-01) | 1. Open `/sign-in`. 2. Enter `qa.new1@mail.uc.edu` and press Send link. 3. Repeat with `qa.new2@uc.edu`. 4. Open Mailpit (§5.1) and open each link. | Both addresses get the "Check your email" screen. Mailpit holds exactly 1 email per address within 10 s. After the links are opened, `auth.users` and `profiles` each hold 1 row per address. | Not Run |
| TC-001.2 | A non-UC address is rejected before any email (REQ-01, failure) | 1. On `/sign-in`, enter `qa.someone@gmail.com` and press Send link. 2. Check Mailpit. 3. Run `select count(*) from auth.users where email='qa.someone@gmail.com'`. | The page shows exactly "Only UC email addresses can join Roost". Mailpit has 0 new emails. The count is 0. | Not Run |
| TC-001.3 | Spoofed domains and the allowlist (REQ-01, edge, D2 EC-C2-05) | 1. Submit each of `x@mail.uc.edu.evil.com`, `x@evil-uc.edu`, `x@uc.edu.co`. 2. Submit ` QA.Case@MAIL.UC.EDU ` (upper case, surrounding spaces). 3. Submit allowlisted `qa.advisor@example.com`; then remove it from `email_allowlist` and submit it again. | Step 1: all 3 rejected, 0 emails. Step 2: accepted and stored as `qa.case@mail.uc.edu`. Step 3: accepted while allowlisted and rejected after removal, with 0 emails. | Not Run |
| TC-002.1 | A valid link signs the user in (REQ-02) | 1. Request a link for S1. 2. Open it from Mailpit within 60 s. | The browser lands on `/discover` signed in as S1. `auth.sessions` gains 1 row for S1. | Not Run |
| TC-002.2 | A used link creates no session (REQ-02, failure; EC-C2-04) | 1. After TC-002.1, copy the same link. 2. Open it in a new private window. 3. Count S1's rows in `auth.sessions`. | The window shows the sign-in page with the link-expired message and no session. The row count is unchanged. | Not Run |
| TC-002.3 | An expired link and a wrong review password fail (REQ-02, edge) | 1. Set `[auth.email] otp_expiry = 300` in local `supabase/config.toml` and restart. 2. Request a link for S2 and wait 310 s. 3. Open it. 4. Sign in as the review account with a wrong password. | Steps 3 and 4 each create no session and show an error. S2 has 0 rows in `auth.sessions`. | Not Run |
| TC-003.1 | Anonymous table reads and writes are refused (REQ-03) | 1. As AN, `GET /rest/v1/<t>?select=*` for `listings`, `profiles`, `threads`, `messages`, `shortlist`, `reports`. 2. As AN, POST a valid listing body to `/rest/v1/listings`. | Step 1: each response holds 0 rows (200 `[]` or 401). Step 2: 401 or 403 with code `42501`. The `listings` count is unchanged. | Not Run |
| TC-003.2 | API routes need a session (REQ-03) | 1. Without an `Authorization` header, call `GET /api/geocode?q=2600 Clifton Ave`, `/api/places/search?q=Rentmart`, `/api/places/rating?id=ChIJP3LeqIezQYgRs8U5H0Yrlxo`. | Each returns 401 with body `{"error":"sign_in_required"}`. No upstream call is logged. | Not Run |
| TC-003.3 | Expired and tampered tokens are refused (REQ-03, failure) | 1. Take S1's JWT and change the last character of the signature. 2. Call `GET /rest/v1/listings` and `/api/geocode?q=Clifton` with it. 3. Repeat with a JWT whose `exp` has passed. | All 4 calls return 401. No rows are returned. | Not Run |
| TC-105.1 | Lookup rate limits and the 20-listing cap (NFR-05, edge) | 1. As S1, send 31 `/api/geocode` requests within 60 s to one warm instance. 2. As H1 with 19 active listings, insert 2 more. | Step 1: requests 1 to 30 return 200, request 31 returns 429 `slow_down`. Step 2: the 20th insert succeeds, the 21st fails with P0001 "20 active listings". | Not Run |
| TC-109.1 | Sign-in email delivery to UC Mail (NFR-09) | 1. With custom SMTP on (T19), request 20 links over 2 days for 3 team `@mail.uc.edu` inboxes. 2. For each, record the request time and the inbox arrival time, and whether it was in Junk. | ≥ 19 of 20 arrive in the Inbox (not Junk) within 60 s (M-05). Blocked until T19. | Blocked (T19) |
| TC-112.1 | No secrets in the bundle (NFR-12) | 1. Run `npm run build`. 2. Search `.next/static` for the values of `SUPABASE_SERVICE_ROLE_KEY`, the secret key and `GOOGLE_PLACES_API_KEY`. 3. In Google Cloud, read the browser Maps key restrictions. | Step 2: 0 matches. Step 3: the key is limited to the site's address and the Maps JavaScript API. Step 3 is Blocked until T24. | Not Run |

### 4.2 C3 Listing and C4 Screening (owner: Jovan)

| ID | Description | Steps | Expected Result | Status |
|---|---|---|---|---|
| TC-004.1 | Rent bounds (REQ-04, edge; EC-C3-01) | 1. As H1, insert the TS §3.4 listing body 4 times with `rent` = 1, 20000, 0, 20001. | Rent 1 and 20000 return 201. Rent 0 and 20001 return 400 code `23514`. Exactly 2 new rows exist. | Not Run |
| TC-004.2 | Dates, title and photo-count bounds (REQ-04, edge) | 1. Insert with `end_date` = `start_date`; then `end_date` 1 day before `start_date`. 2. Insert titles of 2, 3, 120 and 121 characters. 3. Insert with 8 photos, then with 9. | Accepted: titles of 3 and 120 characters, 8 photos. Rejected with 400 `23514`: both date cases, titles of 2 and 121, 9 photos. One row exists for each accepted insert, and none for the rejected ones. | Not Run |
| TC-004.3 | The post form rejects bad input without writing (REQ-04, failure) | 1. As H1, open `/post` and fill a valid listing, but set the end date before the start date. 2. Press Post. 3. Fix the date and press Post twice quickly (EC-C1-02). | Step 2: an inline error from `lib/copy.ts` shows by the date field, the other fields keep their values, and the `listings` count is unchanged. Step 3: exactly 1 new row. | Not Run |
| TC-005.1 | A flagged phrase holds the listing (REQ-05, AC-01.3) | 1. As H1, post a valid listing whose description contains "No kids please". 2. As H1, open `/mine`. 3. As S1, `GET /rest/v1/listings?id=eq.<id>`. | The row has status `held` and `flagged_phrases` containing "no kids". `/mine` shows "Held for review" with the phrase highlighted. S1 gets 0 rows. | Blocked (T8) |
| TC-005.2 | Look-alike text is caught; innocent substrings are not (REQ-05, edge; EC-C4-03, EC-C4-04) | 1. Post descriptions: (a) "no k1ds", (b) "adults only" with a Cyrillic "а", (c) a flagged phrase at character 0 and another as the last characters, (d) "Christmas lights in the living room". | (a), (b) and (c) are held, with each phrase listed. (d) is active, with `flagged_phrases` empty. | Blocked (T8) |
| TC-005.3 | Screening accuracy on the labelled corpus (REQ-05, M-18) | 1. Run `npm run test:screening`, which posts the 100 corpus descriptions (40 flagged, 60 clean) to local and compares each status to its label. | 40 of 40 flagged are held (recall 100%). ≤ 3 of 60 clean are held (≤ 5%). The report records the phrase-list version. | Blocked (T4, T8) |
| TC-104.1 | Missing phrase list fails closed (NFR-04, failure; EC-C4-05) | 1. In local, rename the `phrase_list` table. 2. As H1, post a clean, valid listing. | The insert fails (400 P0001) or the row is `held`. 0 rows with status `active` come from this post. | Blocked (T8) |
| TC-104.2 | A screening error fails closed (NFR-04, failure; EC-C3-06) | 1. Replace the screening function with one that runs `raise exception 'injected'`. 2. Post a valid listing. 3. Restore the function. | Step 2 returns 400 P0001, and no row is written. | Blocked (T8) |
| TC-104.3 | 100 posts under a fault (NFR-04, M-07) | 1. With the fault from TC-104.2 active, run `scripts/fault-post.ts --count 100`. 2. Count active rows created after the script started. | Count = 0 (100% held or rejected). | Blocked (T8) |
| TC-006.1 | A new listing is visible within 60 s (REQ-06, AC-01.1, M-01) | 1. Context A as S1 on `/list` with no filters. 2. Context B as H1 posts a valid listing; record t0 at the 201 response. 3. Context A refreshes every 5 s; record t1 when the card appears. 4. Repeat 10 times. | t1 − t0 ≤ 60 s in 10 of 10 trials. | Not Run |
| TC-006.2 | A listing starting in the future is visible now (REQ-06, edge) | 1. As H1, post a listing that starts 2027-08-15. 2. As S1, open `/list` with no date filter. | The listing appears within 60 s. | Not Run |
| TC-006.3 | A rejected post never appears (REQ-06, failure) | 1. As H1, post with `landlord_consent` false. 2. As S1, search for its title for 60 s. | The post returns 400. S1 sees 0 matching rows at 60 s. | Not Run |
| TC-020.1 | Landlord consent is required (REQ-20, failure) | 1. On `/post`, leave the consent box unticked. 2. Via REST, insert with `landlord_consent: false` and again with the field omitted. | Step 1: the fee fields stay hidden and Post is refused with the consent message. Step 2: both return 400 `23514`. 0 rows. | Not Run |
| TC-020.2 | Fee split is shown and adds up (REQ-20, M-21) | 1. Post with fee $150 and host share 50%. 2. Open the listing and `/compare` with it and L-A. 3. Run the Vitest fee-split table (fee 0 to 300 × share 0 to 100). | Step 2: both show host $75 and sublessee $75. Step 3: host part + sublessee part = fee in every row, with 0 failures. | Not Run |
| TC-020.3 | Fee and share bounds (REQ-20, edge) | 1. Insert with fee 0, then 20000 (share 0 and 100). 2. Insert with fee −1, fee 20001, share −1, share 101. | Step 1: accepted, and fee 0 shows a $0 split. Step 2: all 4 return 400. Nothing written. | Not Run |
| TC-009.1 | Staff release a held listing, with an audit (REQ-09, failure branch) | 1. Hold a listing (TC-005.1). 2. As H1, call the release RPC. 3. As ST, release it. | Step 2: refused (403 or P0001). Step 3: status `active`, `reviewed_by` = ST and `reviewed_at` set to within 5 s of now. | Blocked (T23) |
| TC-010.1 | The host's own listings and status changes (REQ-10) | 1. As H1, open `/mine`. 2. Press "Still available" on L-A. 3. Mark L-B rented. 4. As S1, search the dates of L-B. | `/mine` shows L-A, L-B, L-R and L-X with their statuses. `confirmed_at` for L-A is within 5 s of now. S1 does not see L-B. | Not Run |
| TC-025.1 | Photo limits, compression, owner folder (REQ-25, edge) | 1. On `/post`, add 9 photos (one is a 6000×4000 JPEG). 2. As S1, upload a file to `H1-id/x.jpg` in `listing-photos`. | Step 1: the 9th is refused. The stored large photo has a 1,600 px long side and its thumbnail 480 px. Step 2: 403. | Not Run |
| TC-106.1 | Server-set names; no partial rows (NFR-06, failure) | 1. As S1, insert a thread with `host_name: "Admin"` and a listing with `host_name: "UC Housing"`. 2. Insert a thread on L-R. 3. Run the orphan query (threads without a listing, messages without a thread). | Step 1: the stored names are the real display names. Step 2: P0001 "no longer available", and no thread row. Step 3: 0 rows (M-08). | Not Run |

### 4.3 C5 Search and Match (owner: Jovan)

| ID | Description | Steps | Expected Result | Status |
|---|---|---|---|---|
| TC-007.1 | Whole-range match (REQ-07, AC-03.1) | 1. As S1 on `/list`, set dates 2027-01-10 to 2027-04-30. | L-A is shown; L-B is not. | Not Run |
| TC-007.2 | Exact and one-day-short boundaries (REQ-07, edge; EC-C5-01, M-17) | 1. Seed listings (a) 01-10 to 04-30, (b) 01-11 to 04-30, (c) 01-10 to 04-29 (2027). 2. Filter 2027-01-10 to 2027-04-30. 3. Run the 30-row Vitest boundary table. | Step 2: only (a) is shown among the three. Step 3: 30 of 30 pass. | Not Run |
| TC-007.3 | Term presets and inactive listings (REQ-07, failure) | 1. Press each of Spring, Summer and Fall. 2. With L-R and L-X covering the Spring dates, press Spring. 3. Type an end date before the start date. | Step 1: the date fields fill with the `TERMS` dates for that term. Step 2: L-R and L-X are not shown. Step 3: a validation message shows and no listing appears that fails the range. | Not Run |
| TC-017.1 | Distance and mile filter (REQ-17, edge, M-20) | 1. Run the Vitest distance table (20 addresses). 2. Filter by 1 mile with a listing seeded at 1.00 mi and another at 1.01 mi. | Step 1: all within ± 0.05 mi. Step 2: the 1.00 mi listing is shown and the 1.01 mi one is hidden. | Not Run |
| TC-019.1 | Fit ranking and Show all (REQ-19, AC-03.2, M-19) | 1. Give S1 preferences that score seeded rooms at 90, 70, 54 and 55. 2. Open Discover. 3. Press Show all. | Step 2: order 90, 70, 55; the 54 room is hidden, with "1 hidden". Step 3: all 4 are shown. | Not Run |
| TC-108.1 | Discover load and filter speed (NFR-08, M-03, M-04) | 1. Seed 200 active listings in staging. 2. Run Lighthouse mobile 9 times on `/discover`. 3. Run the filter timing script 20 times. | LCP p75 ≤ 2.5 s. Filter update ≤ 200 ms in 20 of 20. | Not Run |

### 4.4 C6 Messaging (owner: Mohamed)

| ID | Description | Steps | Expected Result | Status |
|---|---|---|---|---|
| TC-008.1 | Real-time delivery (REQ-08, M-02) | 1. Context A as S1 opens L-A and presses Message host. 2. Context B as H1 opens `/messages`. 3. S1 sends 20 messages "m1" to "m20", 3 s apart. | Each message appears in B without reload, in order. p95 latency ≤ 2 s. | Not Run |
| TC-008.2 | Only participants can read or write (REQ-08, failure; EC-C6-07) | 1. As S2, select `threads` and `messages` where `thread_id` = T1. 2. As S2, insert a message into T1. 3. As S2, subscribe to Realtime `messages` and have S1 send one into T1. | Step 1: 0 rows. Step 2: 403 `42501`. Step 3: S2 receives 0 events. | Not Run |
| TC-008.3 | Message length bounds (REQ-08, edge; EC-C6-01) | 1. As S1 in T1, send "", "   ", 2,000 characters ending in an emoji, and 2,001 characters. | The empty and whitespace messages are refused in the UI. The 2,000-character message is stored whole. The 2,001-character message returns 400. | Not Run |
| TC-008.4 | Thread rules (REQ-08, failure; EC-C6-04, EC-C6-05) | 1. As H1, start a thread on L-A. 2. As S1, start a second thread on L-A. 3. As S1, start a thread on L-R. | Step 1: P0001 "your own listing". Step 2: 409, or the existing T1 opens; one thread row. Step 3: "That listing is no longer available." | Not Run |
| TC-021.1 | Sharing reveals the email (REQ-21, AC-03.3) | 1. As S1, call `get_contact(T1)`. 2. As H1, press Share in T1. 3. As S1, call `get_contact(T1)`. 4. As H1, call `get_contact(T1)`. | Step 1: null. Step 2: one system message "… shared their email" in both views. Step 3: `qa.host@mail.uc.edu`. Step 4: null (S1 has not shared). | Not Run |
| TC-021.2 | System messages cannot be forged (REQ-21, failure) | 1. As S1, insert into `messages` with `kind: "system"`. 2. Insert with `kind: "user"` and body "Host shared their email: fake@x.com". | Step 1: 403 `42501`. Step 2: stored, but displayed as S1's own bubble, not in the system style. | Not Run |
| TC-021.3 | Non-participants cannot share or read (REQ-21, edge) | 1. As S2, call `share_contact(T1)` and `get_contact(T1)`. | Both return "Chat not found." No system message is added to T1. | Not Run |
| TC-022.1 | Old messages are deleted (REQ-22, AC-03.4) | 1. In local, as the service role, insert messages in T1 with `created_at` = now − 31 days and now − 29 days. 2. Run the `roost-delete-old-chats` job command. | The 31-day message is gone. The 29-day message remains. | Not Run |
| TC-022.2 | The 30-day boundary (REQ-22, edge) | 1. Insert messages at now − 30 days + 1 min and now − 30 days − 1 min. 2. Run the job. | The first remains; the second is deleted. | Not Run |
| TC-022.3 | Schedule, notice and job health (REQ-22, failure, M-09) | 1. `select schedule from cron.job where jobname='roost-delete-old-chats'`. 2. Open T1. 3. In pilot, read `cron.job_run_details` for 7 days and count messages older than 31 days. | Step 1: `17 3 * * *`. Step 2: the 30-day notice is visible. Step 3: 7 of 7 runs succeeded; count = 0. | Not Run |
| TC-023.1 | Report once; staff remove (REQ-23, AC-03.5, edge) | 1. As S1, report L-A with "ok" (2 chars), then with "Fake photos" (11). 2. Report L-A again. 3. As ST, set L-A status to removed. | Step 1: the 2-char reason is refused and the 11-char one stored. Step 2: 409 "already reported". Step 3: L-A disappears for S1 and S2. | Not Run |

### 4.5 Cross-cutting: privacy, access control, accessibility (owner: Mohamed)

| ID | Description | Steps | Expected Result | Status |
|---|---|---|---|---|
| TC-101.1 | Automated accessibility scan (NFR-01, M-15) | 1. Run `npx playwright test a11y`, which visits every route in `app/**/page.tsx` signed in as S1 and runs axe with the `wcag2a`, `wcag2aa`, `wcag21aa` tags. | 0 serious or critical violations on every route. The report lists each route scanned. | Blocked (T17) |
| TC-101.2 | Keyboard-only screen-reader task (NFR-01, M-16) | 1. Tester 1 uses NVDA with Chrome on Windows 11; tester 2 uses VoiceOver with Safari on macOS. 2. Each, without a mouse, finds a listing covering 2027-01-10 to 2027-04-30 and sends its host "Is this still available?". | Both complete the task. The log shows each step without sighted help. | Blocked (T17) |
| TC-101.3 | Reduced motion and gesture alternatives (NFR-01, edge; CON-04) | 1. Emulate `prefers-reduced-motion: reduce`. 2. Open Discover and swipe one card with the Like button, one with the → key, and undo with the Undo button. | No card animation runs (computed transition-duration 0 s). All three actions work without dragging. | Not Run |
| TC-102.1 | No emails leak in responses (NFR-02, M-11) | 1. Record a HAR while S1 browses, opens 5 listings, chats in T1 and opens compare. 2. Search the HAR for every seeded email except S1's. | 0 matches. | Not Run |
| TC-102.2 | Profile, shortlist and reports are private (NFR-02, failure) | 1. As S1, select `profiles` where `id` = H1. 2. Select S2's `shortlist` and `reports` rows. 3. Update `profiles.email` for S1. | Steps 1 and 2: 0 rows. Step 3: 403 (column not updatable). | Not Run |
| TC-102.3 | Sharing in one thread does not leak into another (NFR-02, edge) | 1. Run TC-021.1 so H1 has shared in T1. 2. As S2, start thread T2 on L-B (also H1's). 3. As S2, call `get_contact(T2)`. 4. As S1, sign out and back in, then call `get_contact(T1)`. | Step 3: null (H1 shared only in T1). Step 4: H1's email is still returned. | Not Run |
| TC-103.1 | Scripted RLS checks (NFR-03, M-10) | 1. Run `psql -f supabase/tests/rls-checks.sql` against local after migrations 001 to 007. | Every check prints ok; 28 of 28 at `71d351b`. | Not Run |
| TC-103.2 | Every table has RLS (NFR-03, negative control) | 1. `select tablename from pg_tables where schemaname='public' and not rowsecurity`. 2. On a throwaway branch, add a migration creating a table without RLS and push it. | Step 1: 0 rows. Step 2: CI fails on this check. | Not Run |
| TC-103.3 | Anonymous RPC and storage writes are refused (NFR-03, failure) | 1. As AN, call `share_contact`, `get_contact` and `mark_thread_read` with T1's id. 2. As AN, upload `a.jpg` to `listing-photos`. | Every call is refused (401 or permission denied); no row or file changes. | Not Run |
| TC-110.1 | Class test task (NFR-10, M-14) | 1. Recruit 5 UC students who have not used Roost. 2. Give each the task card: "Find a room that covers 2027-01-10 to 2027-04-30 and message its host." 3. Time from the first tap to the sent message, with no help. | ≥ 4 of 5 finish within 3 min. | Not Run |
| TC-111.1 | Uptime over the 7 days before the class test (NFR-11, M-06) | 1. Point the uptime monitor at `/` and one REST read every 5 min, 2027-03-15 to 2027-03-22. | ≥ 1,996 of 2,016 checks return 200. Supabase is on a plan that does not pause. | Blocked (T26) |

### 4.6 Could requirements and REQ-29: smoke cases, run once at M10

| ID | Description | Steps | Expected Result | Status |
|---|---|---|---|---|
| TC-015.1 | Unread count updates live (REQ-15; owner Mohamed) | 1. Context A as H1 on `/discover` with T1 fully read. 2. Context B as S1 sends one message in T1. 3. In A, open T1. | Step 2: the bell in A goes from 0 to 1 within 2 s, with no reload. Step 3: it returns to 0, and H1's `read_at` on T1 is within 5 s of now. Mailpit holds 0 new emails (no message alerts this release). | Not Run |
| TC-016.1 | Rent, bedroom and furnished filters (REQ-16; owner Jovan) | 1. Seed active listings with rent 599, 600, 900 and 901; bedrooms 1, 3, 4 and 5; and one unfurnished. 2. As S1 on `/list`, set rent 600 to 900. 3. Clear it and pick 4+ bedrooms. 4. Clear it and turn on Furnished. | Step 2: only the 600 and 900 listings show. Step 3: only the 4- and 5-bedroom listings show. Step 4: the unfurnished listing is hidden. | Not Run |
| TC-018.1 | Nearest stops and the stop map (REQ-18; owner Jovan) | 1. Seed a listing at a known coordinate. 2. Open it. 3. Tap the shuttle distance. | Step 2: the shuttle stop shown is the nearest of the 53 stops in `lib/transit.ts` (checked by hand), with distance within ± 0.05 mi. The bus stop is labelled sample data until T21. Step 3: a map opens with 3 markers: stop, listing and campus. | Not Run |
| TC-024.1 | Save and compare (REQ-24; owner Mohamed) | 1. As S1, save L-A, L-B and one more listing. 2. Open compare with 2, then 3 of them. 3. Try to add a fourth. 4. Sign out and back in. 5. As S2, read S1's `shortlist` rows. | Step 2: each column shows rent, the fee split in dollars, distance and fit. Step 3: refused. Step 4: all 3 are still saved. Step 5: 0 rows. | Not Run |
| TC-026.1 | Swipe, list and map share filters (REQ-26; owner Mohamed) | 1. On Discover, set Spring and 5 mi. 2. Switch to the list, then the map. 3. On Discover, pass one card by dragging, one with the Like button and one with the → key, then press Undo. | Step 2: the three views show the same set of listings (same count). Step 3: each action moves one card, and Undo restores the last one. | Not Run |
| TC-027.1 | Live Google rating (REQ-27, CON-09; owner Danvanth) | 1. Open a listing whose company is in `property_groups`. 2. Read the `/api/places/rating` response headers. 3. Read the listing row. 4. On staging, unset `GOOGLE_PLACES_API_KEY` and reload. | Step 1: stars, review count and Google attribution show. Step 2: `Cache-Control: no-store`. Step 3: only `google_place_id` is stored (no rating column). Step 4: the route returns 503 and the listing still renders, without the rating. | Not Run |
| TC-028.1 | "May be taken" label (REQ-28; owner Jovan) | 1. Set `confirmed_at` to now − 10 days on one listing and now − 10 days − 1 h on another. 2. Open both. 3. As the host, press "Still available" on the second. | Step 2: only the second shows "may be taken". Step 3: the label is gone. | Not Run |
| TC-029.1 | Suggested questions with a daily cap (REQ-29; owner Team) | 1. Open an active listing and ask for suggested questions. 2. Read the server log of the provider request. 3. Set the day's `est_cost_cents` to the cap and ask again. 4. Search `.next/static` for `LLM_API_KEY`'s value. | Step 1: 3 questions, `source: "llm"`. Step 2: the request contains only the listing's public fields: no email, name, chat text or ratings. Step 3: 3 fallback questions, `source: "fallback"`, and no provider call is logged. Step 4: 0 matches. | Blocked (T27, GQ-15) |

### 4.7 Constraints: inspection and analysis cases, run at sign-off (§8.2)

| ID | Description | Steps | Expected Result | Status |
|---|---|---|---|---|
| TC-201.1 | Cost analysis (CON-01; owner Danvanth) | 1. Read the Vercel, Supabase and Google Cloud billing pages for the last full month. 2. Price the launch setup from the providers' current price lists. 3. Read the Google Cloud quota and budget-alert settings. | Step 1: development spend is $0. Step 2: the launch estimate is ≤ $25 per month. Step 3: a daily quota and a budget alert exist on each Google key. Saved as a cost sheet under `evidence/`. | Not Run |
| TC-202.1 | Privacy and row access review (CON-02; owner Mohamed) | 1. List every RLS policy and SECURITY DEFINER function (`pg_policies`, `pg_proc`). 2. Compare each to TS §3.3 and §3.5. | Each policy and function matches the spec, with no policy wider than stated. TC-102.1 to TC-102.3 and TC-103.1 to TC-103.3 have passed. | Not Run |
| TC-203.1 | Fair Housing review (CON-03; owner Jovan) | 1. List every filter, roommate question and listing field. 2. Check each against the protected classes in 42 U.S.C. §3604 and Ohio R.C. 4112.02. | No filter or question targets a protected class. TC-005.1 to TC-005.3 have passed. The advisor has signed off the roommate wording (GQ-12). | Not Run |
| TC-204.1 | Accessibility design review (CON-04; owner Mohamed) | 1. Walk each route and list every gesture and every coloured status. | Every gesture has a button and keyboard alternative, and no status is shown by colour alone. TC-101.1 to TC-101.3 have passed. | Not Run |
| TC-205.1 | Managed-services inventory (CON-05; owner Danvanth) | 1. List every running service and who patches it. | Only Vercel, Supabase, Google, OpenStreetMap and the SMTP provider; no server that the team patches. | Not Run |
| TC-206.1 | Identity configuration (CON-06; owner Danvanth) | 1. Read the Supabase Auth provider settings. | Email link is the only provider for real users; no SAML or SSO; the review-account password is disabled after review (T24). | Not Run |
| TC-207.1 | Schedule tracking (CON-07; owner Jovan) | 1. At each milestone review, compare [Tasklist.md](Tasklist.md) task status with the milestone dates. | Each milestone is met or has a recorded re-plan; M10 is met by 2027-04-09 or the M10–M11 buffer is used with a recorded decision. | Not Run |
| TC-208.1 | Email path configuration (CON-08; owner Danvanth) | 1. Read the Supabase Auth SMTP and CAPTCHA settings. | Custom SMTP is on (T19), CAPTCHA is on (T22), and TC-109.1 has passed. | Not Run |
| TC-209.1 | Third-party terms checklist (CON-09; owner Danvanth) | 1. Check the rating route's headers, the `listings` columns, the attribution on screen and the geocode route's code. | Ratings are `no-store`; only Place IDs are stored; Google attribution is shown; Nominatim is called server-side with a User-Agent, at most 1 request per second, cached 24 h. | Not Run |

## 5. Test Environment

### 5.1 Environments

| | Development | Staging | Pilot |
|---|---|---|---|
| Purpose | Unit and integration tests, every push | System tests, performance, security scans, before each milestone review | Acceptance: class test, screen-reader sessions, inbox test, uptime |
| Web | `npm run dev` on `localhost:3000` | Vercel preview deployment of the release branch | https://roost-uc-sublease.vercel.app (production) |
| Database | Supabase CLI local stack (Docker): Postgres 17, Auth, Realtime, Storage, with Mailpit capturing all email at `localhost:54324` | Separate Supabase project `roost-staging` (Free), migrations 001 to 007 + test seed; created under T25 | Supabase project `roost-uc-sublease` on Pro (T26), real data, no test seed |
| Email | Mailpit (nothing leaves the laptop) | Custom SMTP to team inboxes only | Custom SMTP to real `@mail.uc.edu` users (T19) |
| Third-party APIs | Nominatim and Places mocked with recorded responses; a Places key is never on a laptop | Real APIs with a test key capped at 100 calls per day | Real APIs with the production key, quota and budget alert (T24) |
| Who runs | Every developer; CI on each pull request | Test lead before M6, M7, M8, M10 | Test lead with testers and the advisor |

### 5.2 Software and devices

| Item | Version (pinned) |
|---|---|
| Node.js | 22 LTS (`.nvmrc`) |
| Next.js / React / TypeScript | 16.4 / 19 / 5, from `package-lock.json` |
| Supabase CLI | 2.x, version pinned in `package.json` devDependencies |
| Test tools | Vitest 3, Playwright 1.5x with its bundled Chromium, WebKit and Firefox builds, @axe-core/playwright 4.10, Lighthouse 12 |
| CI | GitHub Actions `ubuntu-24.04` runner (T25) |
| Desktop browsers (manual) | Chrome stable, Safari stable, Firefox stable; exact versions recorded in each test run's evidence file |
| Phone (after T20) | Expo SDK 57 in Expo Go on one iPhone (iOS stable) and one mid-range Android (Moto G Power class, Android stable) |
| Assistive technology | NVDA 2025.x on Windows 11; VoiceOver on the current macOS |
| Network | Development: wired. Performance tests: Lighthouse slow-4G throttling with 4× CPU slowdown. Pilot: the testers' own campus Wi-Fi and cellular, noted in the session log. |

Every run records the commit, the environment and the browser versions in its evidence file (§7), so another person can repeat it.

### 5.3 Seeded test data

`supabase/seed/test.sql` (development and staging only) creates the fixtures in §4: users H1, S1, S2 and ST (in `email_allowlist` on staging); listings L-A, L-B, L-R and L-X; thread T1; the 12 `property_groups`; and, with `--perf`, 200 active listings spread over 0 to 20 miles. It is idempotent: it deletes rows with the `qa.` prefix first. The screening corpus (`tests/fixtures/screening-corpus.json`, 40 flagged and 60 clean descriptions, labelled by Jovan and checked by the advisor) and the 30-row date table are versioned in the repo. No real student data is used outside the pilot.

### 5.4 Acting as a user

Automated tests sign in each fixture user with `supabase.auth.signInWithPassword`, which local and staging enable for `qa.` accounts only. SQL checks use `set local role authenticated; set local "request.jwt.claims" = '{"sub":"<user id>"}';` inside a transaction that is rolled back.

## 6. Pass and Fail Criteria

### 6.1 Each test case

| Result | Condition |
|---|---|
| **Pass** | Every expected result in the row is observed exactly, including every number and message text, on the stated environment and commit. |
| **Fail** | Any expected result differs, a step errors, or a metric misses its threshold in §3 by any amount. Rounding is not allowed (2.51 s fails a 2.5 s limit). |
| **Blocked** | A precondition cannot be met, such as an unbuilt task (T8, T17, T19, T23, T24, T26) or a down environment. Blocked is not Pass. |
| **Not Run** | Not executed yet in this cycle. |

**Flaky automated tests.** A failing automated test is re-run at most twice. It passes only if the re-runs pass and the first failure is traced to the test, not the product. It is fixed or quarantined within one sprint, and a quarantined test counts as Not Run.

**Metric tests.** A metric passes only when its full trial count is met (for example, 10 of 10 for M-01). Fewer trials counts as Not Run, not Pass.

### 6.2 Defect severity

| Severity | Meaning | Example |
|---|---|---|
| Sev-1 | Data leak, access-control bypass, data loss, or a Must flow impossible | S2 reads T1 (TC-008.2); a flagged listing becomes active (TC-005.1) |
| Sev-2 | A Must or Should requirement fails, with a workaround | The rent boundary accepts $20,001 |
| Sev-3 | A Could requirement fails, or a cosmetic or wording problem | Compare column misaligned |

### 6.3 The plan as a whole

The cycle **passes** at M10 when all of these hold:

1. 100% of the cases for Must requirements pass (§4 groups TC-001 to TC-008, TC-020, TC-101 to TC-104), with none Blocked.
2. ≥ 90% of the Should cases pass, and every failing one has an accepted defect with an owner and a target date.
3. Every metric M-01 to M-21 meets its threshold, except those of Should requirements covered by rule 2.
4. 0 open Sev-1 and 0 open Sev-2 defects against Must requirements.
5. The advisor signs off on the validation items in §2.

The cycle **fails** if any of rules 1, 4 or 5 is not met. Then the release candidate is not tagged, the failing cases are re-run after fixes, and M10 moves into the M10–M11 buffer. If REQ-05 or NFR-04 are still Blocked at M8, the team asks the advisor to decide between delaying the release and launching with listings held for manual review.

## 7. Test Schedule

Test activities run in risk order: access control and data integrity first (REQ-01 to REQ-04, NFR-02, NFR-03, NFR-06), then the core flows (REQ-06 to REQ-08, REQ-20 to REQ-22), then screening once it exists, then performance and acceptance. Milestones are the A8 milestones in [Tasklist.md](Tasklist.md) v2.0.

| Milestone (date) | Test activity | Layer | Owner | Evidence |
|---|---|---|---|---|
| M2 Development environment ready (2026-11-13) | Local Supabase stack and seed script; baseline run of `rls-checks.sql` (TC-103.1); TC-001, TC-002 against Mailpit; first inbox delivery test (TC-109.1) after T19 | Integration | Danvanth (auth), Mohamed (RLS) | `evidence/2026-11-13-baseline.md` with the commit, output and Mailpit screenshots |
| M4 Phase 1 done (2026-12-04) | Phrase list v1 and labelled screening corpus reviewed with the advisor; Vitest for date match, distance, fit and fee split (M-17, M-19 to M-21) | Unit | Jovan | Corpus file and Vitest report in the repo; advisor review note |
| Sprints, Jan–Feb 2027 | Every pull request runs lint, build, Vitest, `rls-checks.sql` and the API-route tests in GitHub Actions; a red build blocks the merge | Unit, integration | Mohamed (CI); each component owner for their tests | GitHub Actions run history |
| M6 Walking skeleton (2027-02-05) | Screening trigger tests TC-005, TC-104 (after T8); phone-app smoke run after T20; TC-003, TC-004, TC-020 integration tests green in CI | Integration | Jovan; Mohamed (phone) | CI run link; fault-injection report |
| M7 Core flows end to end (2027-02-26) | Playwright system tests for all Must groups on staging; TC-009 and TC-023 after T23; security scans TC-102.1 and TC-112.1 | System | Mohamed (lead); owners per §4 | Playwright HTML report, HAR scan output |
| M8 Feature complete (2027-03-12) | Full regression on staging; axe scan TC-101.1 (T17); Lighthouse and filter timing TC-108.1; rate limits TC-105.1; go/no-go on REQ-05 and NFR-04 | System | Mohamed; Jovan (performance) | Regression summary (pass / fail / blocked counts by group); Lighthouse JSON |
| M9 User test sessions done (2027-03-26) | Uptime week TC-111.1 (03-15 to 03-22); class test TC-110.1; screen-reader sessions TC-101.2; advisor validation of §2 items | Acceptance | Jovan (class test); Mohamed (accessibility) | Session logs and timings; uptime export; advisor sign-off note |
| M10 Release candidate (2027-04-09) | Regression of every Must and Should case on pilot; Could smoke pass (REQ-15 to REQ-28); defect triage; plan-level decision (§6.3) | System, acceptance | Mohamed; all for sign-off | Final test report; tagged release `v1.0.0-rc` |
| M11 Final demo (2027-04-16) | Demo-day smoke: sign in, post, search, message on the live site | Acceptance | Team | Checklist signed by the team |

## 8. Definition of Done

### 8.1 A feature is done when

- [ ] Every requirement it implements has its TC group in §4. All cases pass on staging, or are Blocked only by another task that is named.
- [ ] Unit tests cover each new pure function, and integration tests cover each new table, policy, trigger or RPC, including at least one failure case.
- [ ] The CI pipeline is green: lint, build, Vitest, `rls-checks.sql`, API tests.
- [ ] Any new table has RLS enabled and a check in `rls-checks.sql` (NFR-03).
- [ ] The axe scan shows 0 serious or critical violations on every changed route (NFR-01).
- [ ] No secret is added to client code (bundle scan, NFR-12).
- [ ] Another team member reviewed and approved the pull request.
- [ ] Documentation is updated: user-facing text in `lib/copy.ts`; RD, TS and this plan if behavior or IDs change, with a version-log entry.
- [ ] 0 open Sev-1 or Sev-2 defects against the feature.
- [ ] The component owner signs off in the pull request.

### 8.2 The project (release 1.0) is done when

- [ ] The plan-level pass criteria in §6.3 are met at M10.
- [ ] The TS §6 traceability matrix shows a result for every TC group, and no Must row is Designed or Planned.
- [ ] CON-01 to CON-09 are signed off by inspection or analysis: the monthly cost estimate is ≤ $25 (CON-01); the Google and OSM terms checklist is complete (CON-09); the rest by review against TS §5.
- [ ] Each test run's evidence file is committed under `evidence/`.
- [ ] 0 open Sev-1 defects; every open Sev-2 has an advisor-accepted workaround; Sev-3 items are listed in the release notes.
- [ ] The user guide, privacy policy and terms are published (T18, T26), and the review account is retired (T24).
- [ ] The test lead, all three team members and the advisor sign the final test report.
