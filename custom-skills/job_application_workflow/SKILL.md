# Prepare a job application

## Confirm the role from the official posting

- Open the posting on the company's own website and use it as the source of record, even when the role was found through LinkedIn or another aggregator.

- Save the company's own posting link with the role so the tracker and the position sheet point to the same source.

- Verify the role is still live, and record the company, role, location, salary range when posted and the date you found it.

## Tailor the resume to the standard

- Start from the user's master resume and the approved standard resume the user designated for format, and tailor the content to the confirmed posting.

- Save one file per position in the user's Drive folder with the company and role in the file name, and keep the approved layout, font, spacing and bullet style.

- Deliver a plain properly formatted PDF or Word file with no visible markdown marks and no em dashes, and use commas or periods instead.

- Check the finished resume page by page against the approved standard PDF before delivery, and fix any drift in bullets, accents, title punctuation, spacing or line breaks.

## Set up the careers site login

- Set up the login when a company is added to the Daily Check watchlist, not on application day: check whether the user already has an account on that careers site and complete the setup then, so later applications sign in automatically with no reset round trip.

- On the first visit to a careers site, use the forgot password flow so a reset email is sent to the user's Gmail, and let the browser only request that email.

- Ask the user to open the reset email in their own Gmail and set the password themselves, then save that login on the secure card.

- Sign in with the saved vault login, and do not sign into the user's Gmail inside the cloud browser.

- When a saved login is rejected, request a fresh reset email and repeat the same flow instead of guessing or reusing an unverified password.

- Careers-site accounts are per company tenant, even on the same platform: a Workday or SuccessFactors login saved for one company does not work at another company on the same platform. Each company gets its own vault entry.

## Prepare the application and update the tracker

- Before filling, read the site playbook for that company in `~/workspace/job-automation/site-playbooks.md`: it records the login route, the flow, the site's quirks, and the fields to verify after any profile carryover. After each application, add or update that company's playbook entry with what was learned, so the next application at the same company starts from it.

- Fill the application with the user's standard answers, and check any question about prior consideration or prior employment against the user's history at that company first.

- Leave the final review and submit to the user, and hold any draft or outreach for the user's explicit go ahead.

- Update the tracker with the official posting link, the tailored resume link, the status and the next step, and report what is ready for review.

## Available connectors

- [Google Drive](/opt/hatch/connectors/google_drive/CONNECTOR.md) for saving the tailored resume and the position sheet in the user's folder.

- [Gmail](/opt/hatch/connectors/gmail/CONNECTOR.md) for locating reset emails and application confirmations when the user asks you to check them.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- When a role is found through an aggregator, go straight to the company's own careers site before tailoring anything, so the resume and tracker never rest on a stale copy.

- When a careers site blocks a duplicate application, report the existing application and stop instead of submitting again.
