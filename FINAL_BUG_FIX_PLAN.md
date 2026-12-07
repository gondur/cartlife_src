# Cart Life implementation plan for known bugs

Prepared 2026-12-03 against revision `2e90c207bd6b41460fda7fd487b001d4dc6a8d87` with AGS editor and Windows engine 3.6.3.17.

This is the execution entry point for a coding agent. The original investigation (2026-12-03) was planning only; most work packages have since been implemented and are tracked in [KNOWN_BUGS.md](KNOWN_BUGS.md). The section "Remaining unresolved bugs (2026-12-07)" below supersedes the original execution order for what is left to do.

Use [BUG_FIX_PLAN.md](cartlife_fix%20docs/Archive/BUG_FIX_PLAN.md) for detailed register, bagel, inventory and warning analysis. Use [COMPLEX_BUG_DIAGNOSIS.md](cartlife_fix%20docs/Archive/COMPLEX_BUG_DIAGNOSIS.md) for tracing instructions and [KNOWN_BUGS.md](KNOWN_BUGS.md) for report provenance and reproduction status. The findings here supersede earlier statements that the cases below had only source evidence or required a larger-model handoff. Historical reports can describe several independent defects.

## Remaining unresolved bugs (2026-12-07)

Status source: the `KNOWN_BUGS.md` summary table on `master` at `278530e`. Thirteen rows are **Unresolved** (no fix made). Everything else is Verified or Needs review, and most Needs-review rows wait on natural-play checks in the ledger checklist, not on code. This plan was assembled from the ledger without new investigation or diagnosis.

### Tier 1: concrete observations with code leads (do first)

| Bug | Known information | Next step |
| --- | --- | --- |
| NEW-004 intermittent missing newspaper deliveries | **Fixed, Needs review.** Both days reproduced. Wednesday: a bus ride started between 4 and 5 a.m. skipped the exact 5:00 minute the delivery checked. Friday: a wake between midnight and 2:59 a.m. expired the contract before the 5 a.m. delivery (`room29.asc`). Delivery now runs once per day at or after 5 a.m. in `GlobalScript.asc`, with a room-entry safety net that restores a delivered stack if it goes missing. The fix and seeded validation are in `KNOWN_BUGS.md`. | Run the NEW-004 checklist item in normal play. |
| NEW-006 Meadow stands at the delivery location all day | **Fixed, Needs review** (`1d252aa`, #34). Re-picking a passerby already walking in the room re-locked their view and froze them; a misplaced `else` also put Meadow in Franklin's passerby list. | Run the NEW-006 checklist item in normal play. |
| NEW-008 Vinny stuck in front of the stand | **Fixed, Needs review.** His visit spawned while the stand was carried and walked him to a stop at the stand, where the queue could not admit him. The visit now waits for an open stand and walks past like other customers; his permit-dialogue exits now leave the queue. Fix and seeded validation are in `KNOWN_BUGS.md`. | Run the NEW-008 checklist item in normal play. |
| NEW-002 cannot sleep after recovering the cat | **Closed, not a bug.** The motel bed only offers sleep below 60 of 120 rest (`room7.asc:778`); the player's bar was full. | None. |
| NEW-001 / NEW-003 clipped dialogue / Wednesday display | NEW-001: fourth and later dialogue lines clipped at the top, first seen in the tutorial, no screenshot kept. NEW-003: Wednesday display clipped, screenshot is in the test chat. Do not assume a shared cause. | Reproduce each; check every weekday for NEW-003. Cosmetic, low severity. |

### Tier 2: register and money cluster (one batch)

Shared code area: `GlobalScript.asc` around 14300-14590 (`changebillslot`, `changeslot`, `changeclimbing`). R1-R4 and C1 already fixed the reproduced defects there, so first sort which reported symptoms they cover. Playthrough checks for R2, R3/R4, C1 and Q1 may close rows without new code.

| Bug | Known information |
| --- | --- |
| Georgetonian papers, other missing change, denomination workaround | Only named in Steam threads, no steps. Denomination workaround: switching denominations worked; one reply speculates inefficient combinations are rejected. R3/R4 moved the Georgetonian shortcut onto the shared payment setup, so it may be partly covered. |
| Register negative balance, failed opening, blocked transaction, cash/save corruption | Reports: registers not refilling, locked drawer, waiting about 20 s for timeout before backing out, a $6.25 coffee sale with customers paying only up to $5 blocking backing out, one save "completely screwed". Overlaps R1-R4. |
| Register crash serving three customers; inconsistent daughter state | Crash reported as Melanie serving three customers (see C1 The Three, Needs review). Daughter appeared to be at the ex-husband's home yet still available for school (see N2/N2b, Needs review). Re-read those fixes before treating this as new. |

### Tier 3: content audit and vague reports (last, mostly triage)

| Bug | Known information |
| --- | --- |
| Cream-cheese preparation instructions / unavailable bagel ingredients | A player found no blend action for cream cheese; another claims blueberries, garlic and cheddar were unavailable. May be missing content. Compare recipes against vendor stock. |
| Product/content reports (hot dogs, blueberries, nutmeg) | Developer says to avoid hot dogs (except Logan's) and not to look for blueberries or nutmeg. Merge with the item above as one content-availability audit (see B2). |
| Vinny unlock and smaller UI/state anomalies | Anecdotal, build-specific. The grayed sale button (U2) and full-size characters (M1) are handled separately. See U4. |
| "Fatality" source comment | `CustomFunctions.asc:9758` says it seemed fixed in an April 30 update. Not runtime-verified; no symptom recorded. Closure and approaching-customer controls passed (C1). |
| Historical broken tutorial after a passerby | The speaker mix-up is fixed under T1. This row is the unspecified leftover. Wait for the T1 interrupted and rejected-price playthrough paths. |
| Occasional scripting error / unspecified second-day game-ending | No error text, steps or room. Capture the full AGS error, room and preceding actions if it recurs; otherwise leave parked. |

### Recommended order

1. NEW-001/NEW-003 (NEW-004, NEW-006 and NEW-008 are fixed and awaiting playthrough checks; NEW-002 is closed as intended behavior).
2. Register cluster (Tier 2), starting with the Needs-review playthrough checks.
3. Content audit (B2 and the product reports).
4. Remaining Tier 3 rows, driven by future playthrough evidence.

Each fix follows the completion rules below and the ledger's rule: a status becomes Verified only after in-game validation, with build, steps and results recorded.

## Evidence and limits

The baseline project compiled with existing event-handler warnings. Diagnostic builds used isolated save/config directories, SDL dummy video/audio, scripted starting states, calls to existing interaction handlers, and accelerated execution. Some dialogue tests shortened text pauses. These establish behavior from the recorded states. Normal input, appearance, save compatibility and progression from character selection still require validation. Engine fatal errors sometimes returned process exit code zero, so inspect the full runtime output and require an explicit completion marker.

The temporary evidence directory for this pass is `C:\Users\popcheese\AppData\Local\Temp\CartLife-investigation-1796319826358`. Each case has `trace.txt`, `stdout.txt`, `stderr.txt` and a flag selecting the scenario. The `project` subdirectory contains the diagnostic source and build. Earlier Su Chin and Laura comparisons are in `C:\Users\popcheese\AppData\Local\Temp\CartLife-N1-1796318863561`. Temporary files may be cleared by Windows. The durable outcomes and reproduction recipes are recorded below and in the ledger.

## Execution order and completion rules

The table below is the original 2026-12-03 order and is retained as history. Packages 1-9 have been implemented (see `KNOWN_BUGS.md` for status); package 10 is covered by the section above.

| Order | Work package | Dependencies |
| --- | --- | --- |
| 1 | W1 baseline and event-link inventory | None |
| 2 | B1a four-entry preparation crash and Q1 queue bounds | Baseline |
| 3 | R1/R2 register phases, allocation and cancellation | Baseline |
| 4 | R3 tender and R4 upgrade verification | R1/R2 |
| 5 | N1 Su Chin and N2a Laura menu relocation | Baseline, room-hook review |
| 6 | F1 inventory, H1 refused hot dogs, B1b topping orders, S1 specials | Register regressions available |
| 7 | U2 sale-button eligibility and C1a animation cleanup | Sale lifecycle understood |
| 8 | N2b school/weekend schedule and T1 tutorial | Focused normal-progression checkpoints |
| 9 | B2 recipe/content verification, U3 menu selection, U4 edition unlock, G1 basilica | Relevant setup available |
| 10 | Evidence-dependent cases in the final section | Trigger/save/error supplied |

For each package, reproduce the specific defect first, implement a narrow correction, compile the full project, exercise normal input, repeat the next interaction, and test save/load around the affected flow. Record the build, inputs, expected/actual values and result. Source defects can be implemented with a focused regression, while reports without a defined failure remain pending. Preserve unrelated changes, generated assets and editor state. Use DCO sign-off if instructed to commit.

When adding script state, assess older-save compatibility before choosing its representation. A diagnostic save created with added globals may require its matching diagnostic build. Keep an untouched original save. Define migration or supported recovery behavior explicitly if the engine accepts an older save with stale transaction state. Ship evidence of gameplay validation with each fix. A successful compile alone cannot close a gameplay report.

## B1a preparation quiz crash

**Reproduced.** In `GlobalScript.asc`, `step1_OnClick` builds distractors for menus with at least four entries. A topping changes `saleitem` to a value outside the base menu. With exactly four entries, the fallback compares it to `Menu.Items[4]` and terminates with `ListBox.Items: invalid index specified` at original source line 1722. The four-entry plain-bagel control and five-entry topping control both opened confirmation successfully.

1. Reproduce using a four-item menu containing Plain Bagel, Coffee, Milk and Hot Dog, with an accepted cream-cheese order. Click the first preparation step.
2. Build distractors using valid indexes and exclude the accepted order where applicable. Handle transformed topping identities independently of whether the base menu contains their display name. Preserve the A/B/C/D mapping.
3. Validate menu counts 0–5 and the largest supported menu, each answer position, plain and topping orders. Zero-item sales should cancel safely. Check both labels with the longest PB+J name visually. Shortening labels can address wrapping, while the index error requires its own correction.

This crash could explain some unspecified sale errors. The original Melanie report has insufficient information to establish that connection.

## Q1 queue capacity and removal ownership

**Reproduced overflow.** `GlobalScript.asc` around 2958–2968 writes `que[queposition]` into a ten-entry array. `willstopabovemaxcue` permits admission beyond the usual reputation limit without checking physical capacity. In a seeded full queue, George has that property and the next admission crashed at line 2966 with index 10 outside 0–9. The three-entry control admitted him at index 3 and continued.

**Source defect requiring a focused regression.** `CustomFunctions.asc:breakaway` shifts the entire queue for any departing character and leaves the last entry uncleared. `closeupshop` calls it while iterating and clearing the same array. This can skip queued characters or retain stale entries. The full-queue crash does not establish the cause of the historical three-person sale report.

1. Bound every queue write against actual capacity, including priority encounters. A priority customer can exceed the ordinary limit only while an array slot exists.
2. Make removal identify the departing member. Shift once from that member, clear the tail and update the count once. A departing passerby outside the queue should preserve it.
3. Make shop closure drain a stable queue through the same removal semantics. Audit all `breakaway`, `customerbreakaway` and queue writers before changing their shared behavior.
4. Test empty, one, three and ten customers, priority arrivals at capacity, departure of head/middle/tail/nonmember, timeout, rejection and shop closure. Confirm every retained member occurs once and count stays within capacity. Test old saves containing inconsistent count/tail data with an explicit recovery rule.

## R1–R4 register lifecycle and money

**Reproduced R1.** Calling the lock handler twice during opening enters `Botch` on the second click while `drawerisslid` is false. `cr_lock_OnClick` sends any failed opening condition directly to answer checking.

**Reproduced R2 allocation.** Add three $1 bills, take the middle bill, add $5. The resulting occupancy is `[1,0,2,0,0]`. The third bill is overwritten and the running amount is $7 while visible money totals $6. The count-of-occupied allocator chooses an occupied index. Coins use the same pattern.

**Reproduced R2 cancellation.** Fill five bill slots and let patience expire. The timeout hides the register and stops counting but leaves slot 4 occupied. Starting a $1 payment leaves that stale final slot and hides the denomination controls again.

**Reproduced R3 representation.** Set tender to $7 for a $6.25 sale and run `payup`. Taking all visible bills leaves $2 in the running amount. The displayed bills total $5. Separate tender-selection branches can choose $5 even when the price exceeds it.

Implement the shared phase model, bounded free-slot allocation and cancellation operation described in BUG_FIX_PLAN sections 3/R1–R2. Include the lock, drawer and keyboard/mouse cursor paths. Initialization must clear old state before building tender. All exits must release input and clear occupancy, visuals, totals and animation flags. Fullness must inspect all slots. Invisible/empty controls must have no monetary effect.

Then centralize tender selection/decomposition across regular preparation and Georgetonian shortcuts. Use integer cents locally and ensure tender covers the price and can be represented by the controls. Preserve current five-bill/nine-coin capacity through supported tender choices. Determine the actual maximum price from slider limits and test that boundary. Validate $0, $0.01, $0.99, $1, $4.99, $5, $5.01, $6.25, $10 and $20 boundaries, exact and rounded tender, tips, keep-change, retries, timeout, stock exhaustion and consecutive sales for each character.

The upgrade promises a displayed answer in this checkout. Verify the purchase, battery, displayed amount and persistence after the lifecycle correction. Record the automatic-dispensing complaint against that stated behavior. The earlier plan contains the dialogue and code anchors.

## N1 Su Chin and the cat search

The ledger contains the repeated engine reproduction. Stage 8 brings Su Chin outside through timer 14. Office entry triggers exterior cleanup that moves her to room 1. Reentry placement begins at stage 13, and the entrance timer has already fired. Both street exits block departure during stages 8/9.

1. Use a normal checkpoint immediately before the timed entrance and compare office visits before her appearance, after appearance before conversation, and after conversation at stage 9.
2. Preserve whether the entrance has happened and reconcile her scene presence on return for the active cat-search stage. Choose representation after checking save compatibility and the existing timer/plot transitions. Restarting a conversation or granting progression would hide the missing placement.
3. A scratch comparison that restored her at stage-8 office return kept her present. Treat it as evidence for placement responsibility. Validate visibility, position, dialogue, follower state and completion of finding the cat before adopting the final implementation.
4. Regress daytime broom scenes from stage 13, stand visits at odd plot values, after-hours office access and George's presence. Room 28 has unlinked cleanup warnings, so inspect actual hooks before moving any shared restoration there.

## N2 Laura schedule

### N2a menu-close relocation

Reproduced from Saturday 7:30 with `mel_lostcustody=true`. House entry put Laura offstage. Closing the ordinary menu at 7:32 moved her into room 2 while the flag remained true. Waiting without using the menu preserved her absence. A scratch guard using that flag prevented relocation.

Guard the `GlobalScript.asc:4233` placement with the actual school-morning eligibility and Laura's current schedule. Validate normal weekday departure, a weekend visit, permanently lost custody, tutorial/menu flow, multiple closes, and save/load. The flag currently represents both weekend absence and custody loss, so avoid a broader reinterpretation in this small patch.

### N2b Saturday pickup and clock consistency

Dialogue in `DialogRequesting.asc` around 11601–11612 says Seth will collect Laura Saturday morning. House entry arms timer 4 only while the player is home and `mel_lostcustody` is false. School placement/travel lacks complete weekday guards. School return has a source inconsistency setting 4 p.m. alongside `milhour=15`. Two bus paths duplicate midnight resets.

Write a transition table from Friday evening through Monday using existing dialogue, day and plot conditions. Confirm Saturday school availability against that table, then make school offers and location writers use the same eligibility. Establish pickup as a schedule event with explicit completion and reconcile it on home entry. Avoid repeated pickup or indefinite postponement by reentry. Centralize the duplicated clock conversion/reset only to the extent needed for consistent transitions.

Test waiting at home, leaving/reentering before pickup, being away at pickup time and returning, school travel, menu close, midnight by ordinary time and each bus direction. Log timer expiry inside its existing branch. Extra `IsTimerExpired` probes consume events. The current evidence establishes several mechanisms, while the exact historical missed-pickup route still needs the Friday/Saturday checkpoint.

## F1 buns and H1 rejected hot dogs

**Reproduced F1.** Eating the final bun leaves its inventory token. A second use sets quantity to -1 and increments eaten count again. Hot-dog availability tests nonzero counts, and successful sales omit bun consumption.

Require positive stock at use/sale entry, remove exhausted inventory tokens, normalize invalid exhausted stock at a supported boundary, and consume one bun per successful dog. Validate the last bun, retry, retained-token/negative-count saves, restocking, all topping variants and failed preparation waste.

**Reproduced H1.** Sebastian's sauerkraut preference with a $40 surcharge and a normal base price was tested with each refusal choice forced separately. Both paths removed the customer from the queue and still opened `gMake`. The plain fallback also removed the customer before preparation. `Toppins` falls through after `customerbreakaway` to `Make`.

**H1 status (2026-12-04): Fixed for refusal fallthrough and premature plain-fallback departure.** All nine hot-dog refusal paths now return after cleanup; the sauerkraut plain fallback retains the buyer. The uninstrumented project compiled in AGS 3.6.3.17, and an 18-case seeded engine matrix passed. See `KNOWN_BUGS.md` for validation scope and the remaining normal checkout check. The broader pricing and inventory cases below remain separate follow-up work.

Return a clear accepted/plain/cancelled result from negotiation. Cancelled orders exit before preparation, stock mutation or another queue advance. Plain fallback retains the buyer and base price through one complete sale. Check every topping, exactly $0.01 surcharges as well as free/paid prices, unavailable stock, acceptance, refusal, fallback and next customer.

## B1b bagel topping orders and S1 specials

**Reproduced cream-cheese acceptance.** Toney accepted purchased cheese, but the order stayed `Plain Bagel` at $1 with a $0.50 topping. The homemade branch changed identity but retained the $1 quote and consumed homemade cheese before checkout. Source checkout can consume it again and checks `cream_remaining` for purchased cheese.

Finalize one order identity, accepted total and selected ingredient source at acceptance. Use it for preparation, tender, settlement, accounting and notification. Consume stock once at the defined successful/wasted preparation point. Provide complete PB+J and lox preparation and settlement, clear stale preparation phrases and fix the toasted branch's unrelated cheese decrement. Follow the full B1 acceptance matrix in the earlier plan, including both cheese sources, last unit, free/paid topping, rejection and timeout. B1a's index fix should land first.

For specials, reproduce with distinct batch prices and names. Correct batch-2 wallet credit to its own price, affordability to the selected special's price, and restock matching across all existing names before using an empty slot. Test each of four batches, restocking batches 2–4 with other slots free, full capacity and a fifth recipe. The historical unspecified specials complaint remains broader than these source findings.

## U2 grayed sale button

**Status (2026-12-06):** Fixed in the repository and verified in [Andrus playthrough 1](KNOWN_BUGS.md) with Bramford's disabled purchase area. The disabled state appears blank rather than gray. Normal stand-customer and council-cleaner checks remain open; see `KNOWN_BUGS.md`.

The guide identifies the council cleaner, then a stale gray button at the stand. `BuyorTalk` sets the sprite from dialogue option 3, while `tbSale_OnClick` always calls `speakmind(351)`. A handler test with that option off found sprite 6779, `Enabled=true`, `Clickable=true`, and entry into `Genericbuy`.

Use one eligibility predicate for sale appearance, input and dispatch. Recompute it for the current NPC/location/stand state. Restore it for valid stand customers after a disabled conversation. Validate the council cleaner, ordinary stand buyers, Clarence in room 36, empty menu, hungry/tired conversation restrictions, and returning to the stand. Preserve the existing supported rules for buying from NPCs. Establish eligibility at the dispatch boundary too, since several inputs can reach it.

## C1 animation cleanup, The Three and shop closing

`button_anim_killer` and the F1 version fail to reset the inner control index for each GUI. A repeating register-lock animation stayed active after cleanup in the engine. Resetting the inner index in a scratch comparison stopped it. Correct traversal and check graphics after cleanup, since stopping an animation can affect image assignments. Preserve intentional visible animations where appropriate. Measure settled active counts across repeated sales, menus, travel and timeout.

A capacity probe started 562 button animations simultaneously on engine 3.6.3.17 and completed. The historical animation-limit crash remains engine/version dependent. Fix the proven cleanup defect with a regression, then obtain the actual error before claiming it resolves the crash.

Re-reading the original Steam report identified “the three,” a named customer group implemented by `TheThree` and `Threebuy`. Prior plans described a three-person queue. Target this customer first. Scripted Melanie-compatible milk orders for two and three units completed checkout and depleted the expected quantity without a crash. These tests used seeded state and direct settlement, so register/preparation/topping inputs still need the affected save or item. Regress The Three, Basinski and Richard's multiple-unit orders through the normal sale UI after R/B fixes.

Andrus shop closure with no queue and with one approaching queued customer both completed in the diagnostic build. The source's fatality comment says it seemed fixed historically. Retain it as a regression case and request the error/stack if it recurs. Low vitality and a normal sales-timeout checkpoint can be checked alongside sale regressions. Further unrelated stress loops require a new lead.

## T1 tutorial, B2 recipe and remaining source leads

**Status (2026-12-06):** The speaker mix-up is fixed in seeded scenarios. Playthrough 1 reached the tutorial's first sale, but the interrupted passerby path and rejected-price path remain untested. See `KNOWN_BUGS.md`.

The tutorial continuation in room 5 uses shared `salebuyer` without restoring Tim, unlike its initial conversation. Both seeded continuation tests armed and fired timer 11, then exceeded their time limit. They provide no differential evidence. The harness set `PaperPrice`, but regular updates derive it from `Slider_paper`, so that setup also needs correction before retrying.

Use one fresh checkpoint at the first menu prompt. Set prices through the UI, then compare uninterrupted continuation with one passerby conversation. Capture owner, plot 100/101/107, timer events and last dialogue action. If ownership is proven to diverge, reestablish Tim and the intended tutorial state at continuation. Test low/normal/high prices, exit/reentry and first sale. End the first investigation after this bounded comparison if it yields no failing route.

For B2, the source implements boil, strain, mix and chill, and binds the Mix action. Verify that sequence through the recipe UI and intermediate counts. Align instructions if they use another action name. Blueberries and nutmeg are described as unavailable by the developer. Garlic/cheddar also need a recipe/vendor-content comparison. Record unsupported ingredients and misleading recipe promises explicitly. New ingredients/assets are a separate content decision.

For U3, `Spin` caps selection at index 13 with 15 items, and 1,000 engine selections never selected index 14. The visible menu has 14 controls, so first establish whether a fifteenth item is supported and reachable. If supported, align menu capacity and selection/dispatch; if capped, enforce the cap consistently. Handle an empty menu by clearing selection and cancelling dispatch. Kyam's marked `sellRandom` line has no demonstrated Kyam-specific failure. Test his 1/2/3/max-item paths and log the actual selected index before changing them.

For U4, this checkout calls `NewScores(3,1)` unconditionally on startup to enable the Everything Edition. Room 1 uses `playstate_bonus` to gate Vinny. Ending routes also contain legacy unlock logic. Verify Vinny on a fresh score file and after each ending against the intended edition. The historical unlock-after-Melanie report does not yet justify an edition-lock change.

For G1, Rebecca is placed in room 2 before the basilica animation. Exercise early return/wake paths as Melanie and retain the guard unless an actual failing stack points there.

For W1, capture all baseline warnings and inventory their actual event owners. Existing shared handlers must retain their current callers. Prioritize StandImage, Room 28 cleanup, preparation step assignments, Room 35 region 3, inventory interactions and GUI background hooks. Resolve a missing connection only after verifying its intended input. Record obsolete event references and legitimate shared-handler warnings individually. Use the existing W1 table for exact owners and acceptance steps.

## Reports requiring player evidence

All cases below remain open with a defined next input. Continue other implementation packages while waiting. A useful report contains build/version, character, day/time, location, recent actions, the untouched save before failure, and exact observed behavior. For a crash, keep full error text and script stack before dismissing it. A short video can identify the action and NPC when names are unknown.

| Report | Current knowledge and smallest useful player action | Coding agent's next diagnostic step |
| --- | --- | --- |
| Oversized walking NPC | Room 36 sets residents to 42%. `genericspawn` can turn off manual scaling on an NPC already present. Forcing its Clarence selection changed manual mode but measured size stayed 42% after ten updates. While normally travelling, capture any giant with the destination, previous location, NPC description and screenshot/video. Save before the same trip if possible. | Trace that NPC's spawn, room, position, scale and view through the reported transition. Test the identified writer and a control. This lead has yet to reproduce the giant appearance. |
| Screen-edge movement lock | Custom collision queries walkability in viewport-relative coordinates. Report names no room. When it happens, record character, exact screen/landmark, cart carried/open, entry direction, and whether tapping/holding left differs. Preserve a pre-edge save. | Capture the last valid coordinate and first failed left movement, input gates, viewport and mask result. Inspect that room's edges and regions, then correct the demonstrated collision/transition. |
| Melanie crash serving The Three | Two/three milk-unit handler/checkout controls passed. Record item ordered, preparation stage, menu contents, toppings, error and save. | Repeat with The Three on that build, then inspect the first failing stack and multi-order state. |
| `too_many_active_buttons` or occasional scripting error | Cleanup defect confirmed, historical limit crash unproduced on 3.6.3.17. Capture full message, stack, executable version and preceding sale/menu/travel actions. | Compare settled animation inventory and the stack on the actual failing engine. |
| Shop-closing fatality | Basic closure and approaching-customer controls passed. Capture the last action, vitality, stand state, room and full error if it occurs. | Trace close entry/reentry, character rooms and the exact invalid animation/follow call. |
| Missed Saturday pickup | Menu relocation diagnosed. Preserve a Friday evening/Saturday save and note school trip, time away, menu use and home reentry. | Compare scheduled pickup against room timer, weekday and custody writers using N2b. |
| Tutorial still breaks | Current harness timed out in both controls. Save at the menu prompt, talk to one passerby, close dialogue, then use the menu. Record the NPC and prompt that stops progressing. | Run the bounded T1 comparison with slider-derived prices and trace the first divergence. |
| Save damaged after register failure | Stale slots survive timeout. Unreadable serialization has yet to be established. Preserve the original save and say whether it loads, resumes a stuck sale, or errors. | Compare pre/post transaction saves using the matching build and inspect the load error or restored transaction fields. |
| Georgetonian problems beyond cash handling | Shortcut payment path is identified. Record whether the problem concerns delivery, stock, order confirmation or settlement. | Add the exact failure to R/B regressions or open a separate case from the first divergent value. |
| Unspecified day-two ending or second tutorial issue | Reports omit the failure. Record last successful action, room, character, save and error/visible state. | Localize from that evidence before linking it to N1, T1 or a crash. |
| Bramford askabout | Permits branch and dialog exist. The debug comment supplies no symptom. Try asking about Permits with/without a permit and record wrong option, missing response or crash. | Trace keyword, owner, inventory and selected dialog option in `AskOnly.asc` and `DialogRequesting.asc`. |
| Further Kyam, hot-dog, ingredient or unlock problems | Concrete defects and edition/content leads are above. Record any remaining distinct behavior after their targeted tests, with recipe/item or ending identified. | Follow that branch locally and retain separate evidence for additional causes. |

Planning is complete when each report has an implementation package, an explicit verification/classification task, or the evidence request above. Gameplay fixes become complete only after their own acceptance checks pass and the ledger records that result.
