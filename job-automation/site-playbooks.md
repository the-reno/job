# Site playbooks — faster repeat applications

Saved at Rafa's request (Dec 4, 2026): for each bank / application website, keep a short playbook so a second application at the same place skips the slow parts. Logins live in Muse's secure vault, never in this file.

## Login setup timing (revised Dec 8, 2026, at Rafa's request for a more automatic login process)

Set up the login when a company is added to the Daily Check watchlist, NOT on application day. The moment a company enters the watchlist: check whether Rafa already has an account on its careers site, run the forgot-password flow if needed, and have him set and save the login once. From then on, sign-in at that company is fully automatic, as Citi proved on Dec 7-8, 2026. The one step that cannot be automated away: Rafa types the new password himself, once per site, on the secure card. Muse never sees, chooses, or stores passwords outside the vault.

Login readiness so far:
- Ready (login saved, sign-in proven): SMBC (SuccessFactors), Morgan Stanley (Workday), Curtiss-Wright (Workday), Citi (Workday).
- First Citizens (iCIMS, login.icims.com): login saved and PROVEN Dec 8, 2026 after a reset and re-save (sign-in also requires an SMS verification code to his phone). Note: Rafa had already applied to the FX Sales VP role (35736) himself on Nov 13, 2026 and it shows Not selected, so no fill was needed.
- Setup pending: Standard Chartered (SuccessFactors; account exists under his Gmail, SC-specific login not yet saved).
- No password needed: Goldman Sachs (email plus one-time code), Anthropic Greenhouse (no account).

## SMBC — SuccessFactors (career8.successfactors.com, company smbcP2)
- First application: Vice President, Corporate Risk Solutions Strategy, New York (Dec 4, 2026).
- Login: saved in the secure vault on Dec 4, 2026 (account email rafatreno@gmail.com). Sign-in fills automatically next time.
- Flow: sign in, open the posting, Apply, upload the tailored resume PDF from the Job Application Automation Drive folder, complete the candidate profile fields (contact details, employment history most recent first: ANZ, PMC Treasury, Delta National Bank, MUFG, HSBC; education; languages English/Portuguese/Spanish), stop at final review for Rafa to check and submit.
- Repeat applications at SMBC: profile data carries over, so only the resume upload and role-specific questions should need doing.

## Password setup for a new careers site — REVISED process (Dec 4, 2026)

The old way (cloud browser signs into Gmail to click the reset link) caused repeated Google 2-Step approval prompts and stalled the First Citizens application. Revised flow, proven with First Citizens on Dec 4, 2026:

1. The browser requests "Forgot password" on the careers site (this step needs no Gmail access).
2. Rafa opens the reset email in his OWN Gmail (phone or his Chrome, where he is already signed in) and clicks the reset link himself.
3. Rafa sets his standard careers-site password on the reset page.
4. Rafa saves that same login through the secure entry card so it lands in the vault for that site.
5. The cloud browser then signs in with the vault login and prepares the application — no Gmail sign-in in the cloud browser, no Google 2-Step loop.

Rule: do not sign into Gmail in the cloud browser for password resets. If a reset link must be clicked by the browser, use Rafa's own Chrome (device browser), where his Gmail session already exists.

## Reuse pattern for other sites
- Many banks share the same platforms (Workday, SuccessFactors, iCIMS, Taleo). A playbook for one bank on a platform largely transfers to the next bank on the same platform: same field order, same profile sections.
- First Citizens uses iCIMS. Playbook to be added when that application is prepared.

## Per-tenant login rule (learned Dec 7, 2026, confirmed twice)

Accounts are per company tenant, even on the same platform. A Workday or SuccessFactors login saved for one company does NOT work at another company on the same platform. Each company gets its own vault entry, set up through the forgot-password flow above. Never retry a rejected login and never guess passwords.

## Morgan Stanley — Workday
- First application: Interest Rate Structuring VP (JR044967), prepared to Review and submitted by Rafa on Dec 4, 2026.
- Login: Morgan Stanley-specific Workday login saved in the vault Dec 4, 2026 (first use of the revised reset flow; the standard password includes a special character, which Workday requires).
- Quirk: the Workday education lookup rejected his schools; the full education record is carried by the uploaded resume.

## Curtiss-Wright — Workday (curtisswright.wd1.myworkdayjobs.com)
- First application: Treasury Analyst, Sr (JR14158), filled to Review Dec 7, 2026; Rafa submitted it himself; confirmation email Dec 7, 2026, 4:02 PM ET.
- Login: Curtiss-Wright-specific Workday login saved in the vault Dec 7, 2026. The Morgan Stanley Workday login was rejected here first (per-tenant rule).
- Flow notes: resume autofill parsed name, city, state, email and phone; last name needed correcting from "Renó" to "Reno"; street address and ZIP were filled by hand. This form had no structured work-history or education fields, so the ANZ role and degrees are carried by the uploaded resume only. Salary field took a single number (95000, top of range). Certification signature format: "Rafael Reno - December 7, 2026".

## Citi — Workday (citi.wd5.myworkdayjobs.com)
- Login: Citi-specific Workday login saved in the vault Dec 7, 2026 via the reset flow.
- First application: Director, Product Management - FX Payments. Filled to Review Dec 7, 2026; Rafa submitted it himself; Citi HR confirmation email Dec 7, 2026, 7:02 PM ET.
- Quirks: the resume autofill route glitched, so the form was built from his October 2026 Citi application and corrected by hand. After any carryover, always verify: ANZ title "Associate Director, Corporate Sales, Global Markets", ANZ end date September 21, 2026, and education years (UNICSUL 2001-2004, PUC-SP 2005-2008, USP 2009-2011). Earlier role descriptions also carry over; check them before submit.
- Second application: Director, Payables Finance (Dec 8, 2026) reused the same login. The first fill was slow, so Rafa asked to stop it and restart; the in-progress draft was deleted from Candidate Home (Related Actions > Delete Application) and a fresh application was filled manually with the complete fact sheet, stopping at Review. Rafa submitted it himself; Citi HR confirmation email Dec 8, 2026, 10:45 AM ET.
- Education lookup: Workday's school lookup returns "No Items" for all his Brazilian universities (UNICSUL, PUC-SP, USP) and offers no free-text option, so education can only be carried by the uploaded resume on Citi Workday too. The form never asked salary, travel, FINRA, or notice period.

## Standard Chartered — SuccessFactors (career2.successfactors.eu)
- Account already exists under his Gmail (confirmed by the Dec 7, 2026 reset email), so this is not a new account.
- The vault SuccessFactors login belongs to a different company's portal and was rejected here (per-tenant rule). The Standard Chartered-specific login was saved in the vault on Dec 8, 2026 and sign-in works.
- CRITICAL: this portal's application form has NO Review step. Its only forward button is "Apply", and clicking it SUBMITS the application immediately. Do not click Apply unless Rafa has explicitly approved submitting. (Learned Dec 8, 2026, when the Solution Sales ED application was submitted by the Apply click; portal status "We're currently reviewing all applications.")
- Skills trap: uploading a resume auto-parses 200+ skills into the Skills section, and the portal caps skills at 100 ("You can only add up to 100 skills" error blocks Apply). Trim to a short relevant list (about 13 kept Dec 8, 2026) before applying. Portal taxonomy has no "Cross-Currency Swaps" or "ISDA" skill; "FX Hedging" maps to "Hedging".
- The Dec 8, 2026 form asked only: My Documents (resume), Profile Information, Skills, Personal Information (previously employed No, referred No, gender Man, ethnic background Hispanic or Latino, source dropdown has motivations only, no "Company website" option). No employment history, education, salary, or authorization questions.

## Mizuho — Workday (mizuho.wd1.myworkdayjobs.com, tenant mizuhoamericas)
- First application: DRS Associate, Derivatives Risk Solutions Americas (R7566), filled Dec 8, 2026 and left at the final Review step (6 of 6); Rafa submitted it himself the same evening, and Mizuho Workday's confirmation email ("Your application has been successfully submitted") arrived Dec 8, 2026 at 8:57 PM ET. A candidate-account password reset email also arrived at 8:42 PM ET that evening from Rafa's own activity, so he may have a candidate account; whether a Mizuho login is saved in the vault is unconfirmed.
- Login surprise: this Workday flow ran entirely as a guest. No sign-in or account-creation page appeared through Review, no login exists yet, and no forgot-password check was needed. Clicking Submit may still prompt account creation at that point.
- Education fields here accept free text (unlike Citi, Morgan Stanley and Curtiss-Wright Workday): all three Brazilian degrees were entered in full (USP 2009-2011, PUC-SP 2005-2008, UNICSUL 2001-2004; UNICSUL field of study chosen as Business Administration/Management, no plain "Business" option).
- Autofill fixes needed: last name "Renó" corrected to Reno; ANZ title completed and end date corrected to 09/2026; MUFG description had been merged into the Delta entry and was cleaned; MUFG and Lloyds entries were missing and added by hand (they appear last on the Review page, in entry order, not chronological).
- Form notes: 15 application questions (authorization Yes, sponsorship No now and future, compensation expectation 200000, notice "None - available immediately", licenses free text "None currently held, able and willing to obtain SIE, Series 7 and Series 63 after joining", previously employed/engaged/relatives all No). No language field anywhere, and no disability question on the Voluntary Disclosures step (Gender Male, Hispanic or Latino Yes, Race White, Veteran not a veteran, terms consented).

## Michael Page (PageGroup) — guest apply
- First application: Latam Sales and Business Development Manager (ref JN-122026-7159915, employer confidential "Global Bank"), filled as guest Dec 8, 2026 and left at the final Apply Now button; Rafa took over the browser and submitted it himself the same evening (the apply page returned with success=true). No confirmation email had arrived as of 8:40 PM ET Dec 8, 2026.
- Guest flow: job detail page > Apply > "Apply with CV" (upload), then "Continue as a guest" (the site noted an existing account for his Gmail and offered sign-in; guest route worked, no password set). Do NOT use "Apply with LinkedIn".
- 3 steps: 1) apply options + email, 2) personal information (name, email, phone digits only, the form rejects "(201) 744-0240" formatting; city/state "Westfield, NJ"; resume upload; mandatory self-ID fields: ethnicity, sex, protected veteran status, Section 503 disability status), 3) employment details (industry Financial Services, sub-industry, current job title, US work authorization, available-to-start date).
- NO Review step: Step 3's only forward button is "Apply Now", which submits. Stop before it.
- The form has NO fields for street address, LinkedIn, employer name, languages, sponsorship, salary expectation, notice period, travel, or source; those live in the uploaded resume only.
- Note: submitting auto-creates a MyPage account for his email (activation link emailed; no password was set during the guest flow).

## Greenhouse (Anthropic)
- No account or login needed. Application is a web form plus the "Why Anthropic?" essay (200 to 400 words).

### Citi Workday (citi.wd5.myworkdayjobs.com) - notes added Dec 8, 2026
- Dec 8, 2026: the vault Citi password saved Dec 7 was REJECTED by Workday ("wrong email or password or account might be locked"). Rafa requested a reset from the sign-in dialog, set a new password from the Gmail reset email, saved it in the vault, and signed in himself in the browser; the signed-in session then carried the fills. If sign-in fails again, do not retry repeatedly (lockout risk); go straight to the reset flow.
- Six applications filled Dec 8, 2026 (Brazil Lead, Services Director, Commercial Bank FX Salesperson, Banker Multinationals, FDC submitted by Rafa from Review; Fixed Income Structurer blocked, see below). Applications have 7 steps; Review is step 7.
- "Autofill with Resume" parser corrections needed on EVERY application: ANZ end date 10/2026 -> 09/2026; MUFG Bank (08/2011-08/2021) and Lloyds TSB (01/2004-01/2005) missing, add manually; delete bogus "Latin" language row; HSBC title = Corporate Treasury Sales, Global Markets; Novartis title = Sales and Financial Controls Intern; last name "Reno" no accent.
- Education shows "No Response": school lookup rejects USP/PUC-SP/UNICSUL, no free text. Degrees ride on the uploaded resume.
- Languages: form offers only Beginner/Fluent/Intermediate (no Native). Used English Fluent, Portuguese Fluent, Spanish Intermediate.
- No FINRA, salary, notice, travel or disability questions on any of the six forms. Brazil Lead form never asked about Series 7/66.
- Fixed Income Structurer posting (jobs.citi.com) maps to Workday req 26978413, the SAME requisition Rafa applied to Oct 20, 2026 and was rejected for Oct 27, 2026; Workday blocks re-application ("You've already applied for this job"). Lesson: check Gmail for a prior application to the same Workday req before building a resume for a Citi posting.

### CastleOak Securities (Greenhouse) - added Dec 9, 2026
- Board: job-boards.greenhouse.io/castleoaksecurities. No account needed. Single-page form with a Submit application button (no separate Review step), so fill everything and stop BEFORE Submit.
- Education rows: school dropdown has no USP/PUC-SP/UNICSUL; select "Other" with degree and discipline; dates are not asked (they ride on the resume).
- FINRA question offers a combined option: "I do NOT currently hold but I am willing to obtain them" - that is the truthful choice for Series 7/63.
- Self-ID on the rendered form had selectable Gender, Hispanic/Latino and Veteran fields only; no selectable Race or Disability fields appeared.
- The "4+ years experience" question bundles money market funds with short-term fixed income, liquidity solutions, treasury/cash management and fintech platforms; Yes is truthful on the treasury/cash side.

### Corpay (Dayforce candidate portal) - added Dec 9, 2026
- Apply path offers "Apply without an Account" (guest, no sign-in). Flow: Candidate Info, then Questionnaire step; final Submit step has a Candidate Acknowledgement checkbox that must stay unchecked until Rafa submits.
- SMS consent default is "Do not consent" - leave it unless Rafa says otherwise. NOTE: this differs from the general standard answer (SMS consent Yes); Dayforce default was left as-is on the Dec 9, 2026 fill.
- Resume autofill creates duplicates (Novartis x2, HSBC split in two) and marks degrees "Not Completed"; fix employment to the exact 7 jobs and set all degrees completed with Brazil/Sao Paulo. Dayforce ACCEPTS the Brazilian schools by name, unlike Workday.
- EEO Race/Ethnicity is a single combined list: only one value can be recorded; Hispanic or Latino was chosen (White could not also be recorded).
- Questionnaire 5 ("Sales Recruitment Event") has 3 required open-text behavioral questions; Rafa approved the Dec 9, 2026 drafts verbatim (PMC deal-contingent hedge day; MUFG three-layer prioritization; communicate-early answer). Reuse only with his approval for other employers.
