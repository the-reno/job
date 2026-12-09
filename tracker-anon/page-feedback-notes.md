# Feedback notes — published demo page (ronu.one/job-tracker)
Recorded Dec 9, 2026, from Rafa's own test of the live page. Notes only, no fixes made yet, per his instruction.

1. **"Add application" button not working** in the job tracker (Daily Check position detail). Reported on the live site. My earlier stub test passed, so this needs a real-browser investigation when he gives the go: check for a JS error on click, whether the view switches to Applications, and whether the new application is created and selected.

2. **"Columns" button not working.** The published page has no working Columns control (the original tracker Space has a Columns menu to show/hide columns). To check/add when fixing.

3. **Adjustable columns wanted in the table.** Rafa wants to adjust column widths in the applications table, like the original tracker: drag column borders to resize, layout remembered between visits.

4. **"Edit company, role and links" not working** (added Dec 9, 2026, later same call). In the published page that control is a plain label with no action; in the original it opens the edit fields for company, role and links. Needs a working edit form when fixing, with the auto-save behaviour in note 5.

5. **Design change, replaces the Save/Remove complaint** (Dec 9, 2026): Rafa said the "Save changes" button was not working, then clarified the design he wants: **no Save changes button and no Remove button at all. Every change saves automatically** as it is made. So when fixing: make all fields (next step, status, and the note 4 edit fields) auto-save on change, and drop both buttons from the detail panel.

6. **Improve search and filter; remove the company-type search** (Dec 9, 2026): rework the search and filter area of the applications view and remove the company-type search/filter part from it.

7. **Find something more sophisticated for search** (Dec 9, 2026): when fixing note 6, look for a more sophisticated search/filter approach than the current row of dropdowns (for example one smart search field with filter chips or suggestions), and bring the option to Rafa rather than just rebuilding the same bar.

8. **Daily Check: remove the "Add a position" block; easier way to add companies** (Dec 9, 2026): in the Daily Check view, remove the "Add a position" form section from the company panel. Instead, make adding new companies easier and more sophisticated (the current page has no add-company control at all); design a simple, polished add-company flow and bring it to Rafa with the other fixes.

9. **Portal link placement; remove the Hide button** (Dec 9, 2026): in the company panel header, the Portal link sits too far to the right; move it closer to the company name. Remove the "Hide" link/button in the Positions section header.
