# Feedback notes — published demo page (ronu.one/job-tracker)
Recorded Dec 9, 2026, from Rafa's own test of the live page. Notes only at first, per his instruction.
STATUS Dec 9, 2026 (later): Rafa gave the go; all nine items were implemented in patch_v2.py, published to ronu.one/job-tracker and to the job repo (tracker-anon/), and verified in the served page (all v2 markers present, no real names). A real-browser click test was run the same day.

1. **"Add application" button not working** in the job tracker (Daily Check position detail). Reported on the live site. My earlier stub test passed, so this needs a real-browser investigation when he gives the go: check for a JS error on click, whether the view switches to Applications, and whether the new application is created and selected.

2. **"Columns" button not working.** The published page has no working Columns control (the original tracker Space has a Columns menu to show/hide columns). To check/add when fixing.

3. **Adjustable columns wanted in the table.** Rafa wants to adjust column widths in the applications table, like the original tracker: drag column borders to resize, layout remembered between visits.

4. **"Edit company, role and links" not working** (added Dec 9, 2026, later same call). In the published page that control is a plain label with no action; in the original it opens the edit fields for company, role and links. Needs a working edit form when fixing, with the auto-save behaviour in note 5.

5. **Design change, replaces the Save/Remove complaint** (Dec 9, 2026): Rafa said the "Save changes" button was not working, then clarified the design he wants: **no Save changes button and no Remove button at all. Every change saves automatically** as it is made. So when fixing: make all fields (next step, status, and the note 4 edit fields) auto-save on change, and drop both buttons from the detail panel.

6. **Improve search and filter; remove the company-type search** (Dec 9, 2026): rework the search and filter area of the applications view and remove the company-type search/filter part from it.

7. **Find something more sophisticated for search** (Dec 9, 2026): when fixing note 6, look for a more sophisticated search/filter approach than the current row of dropdowns (for example one smart search field with filter chips or suggestions), and bring the option to Rafa rather than just rebuilding the same bar.

8. **Daily Check: remove the "Add a position" block; easier way to add companies** (Dec 9, 2026): in the Daily Check view, remove the "Add a position" form section from the company panel. Instead, make adding new companies easier and more sophisticated (the current page has no add-company control at all); design a simple, polished add-company flow and bring it to Rafa with the other fixes.

9. **Portal link placement; remove the Hide button** (Dec 9, 2026): in the company panel header, the Portal link sits too far to the right; move it closer to the company name. Remove the "Hide" link/button in the Positions section header.

## Round 2 notes (Dec 9, 2026, after v2 went live; notes only, do not proceed)

STATUS Dec 9, 2026 (later): Rafa gave the go; all seven items (notes 10-16) were implemented in patch_v3.py, published to ronu.one/job-tracker and to the job repo (tracker-anon/), and verified locally (markers, JS syntax, DOM-stubbed smoke tests of sort/filter/status-dropdown/forms, and a no-real-names scan of the final HTML). How each was solved:
- Note 10: Applications headers for Company, Area, Position, Deadline and Status (plus Date) are now click-to-sort with direction arrows, and the filter row gained per-column controls for Company (dropdown), Position (text), Deadline (dropdown) and Status (dropdown), working together with the existing smart search, status chips and Area/Date filters.
- Note 11: the Applications Status column gained a drag resizer (all 8 columns now resize), and the Daily Check positions table gained drag resizers on all 4 columns including Status; widths persist in localStorage (jt-demo-colw / jt-demo-posw) and Reset columns clears both. Column sizes only; table size unchanged.
- Note 12: the Daily Check position detail now shows the status as a clickable pill; clicking swaps in a dropdown (Noted + all statuses) that auto-saves on change, updates the linked application when there is one, and creates it from the position when there is not.
- Note 13: the Notes box now uses the standard box format (inset background, border, radius, full text color) and its width is capped at 640px, aligned with the Positions table below it.
- Note 14: the Applications list, the Daily Check positions table and the companies list open at a standard height (560px / 440px / 660px) with sticky headers and the rows scrolling inside the table area.
- Note 15: Daily Check add-company is now a proper form (name required; careers/listing link, login status and notes optional), so a company can still be added with only its name but can carry full information.
- Note 16: new positions are added through a proper form (title required; area, location, salary, date found and posting link optional) opened from an "+ Add a position" button in the company panel, instead of an empty row landing in the table.

10. **Filter and sort not working well** (Dec 9, 2026): the filter and sort for the table columns Company, Area, Position, Deadline and Status are not working well. Current state for reference: the page has no column sorting at all, and filtering is only the smart search, status chips, and header dropdowns for Area and Date; there are no per-column filters for Company, Position, Deadline or Status. When Rafa gives the go, add/fix per-column filter and sort for those five columns so they work properly.

11. **Column adjustment missing in all tables** (Dec 9, 2026): column width adjustment is missing in the other tables. Every table needs adjustable column sizes, for every column including the last one. Correction noted the same day: it is the size of the columns only, not the size of the table. Current state for reference: only the Applications table has drag resizers, and its last column (Status) has no resizer; the Daily Check positions table has none. When Rafa gives the go, add column resizing to all tables and all columns, last one included.

12. **Easier status change on a position** (Dec 9, 2026): changing the status of a position should be easier. When you click on the status, it should open a dropdown list, or something even better; no separate specific field should be needed to change the status. Current state for reference: in the Daily Check position detail the status is shown as plain text ("Status: ...") with no way to change it there.

13. **Daily Check Notes box format** (Dec 9, 2026): in the Daily Check view, the Notes sit in a white box that does not match the rest. Give it the standard format used by the other boxes, and eventually align its size (width) with the table below it (the Positions box).

14. **Standard table size on open, with scrolling** (Dec 9, 2026): for all tables, when the website opens the tables should have a standard size, and the list should get a scroll area (rows scroll inside the table instead of stretching the page).

15. **Add company as a proper form** (Dec 9, 2026): in Daily Check, adding a company should be a form where you can put more information, not only the webpage link; but it should still be possible to add a company with only its name.

16. **Same form concept for new positions** (Dec 9, 2026): adding a new position should follow the same concept as note 15, a proper form with the position's information (title, area, location, salary, date, posting link), because right now positions get added without any information and land in the table empty. This revisits round 1 note 8 (which removed the old Add a position block): the new ask is a proper form, not the old block.
