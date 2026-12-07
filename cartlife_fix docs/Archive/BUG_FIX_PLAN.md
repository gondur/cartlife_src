# Cart Life bug investigation and fix plan

> **Archived.** Superseded by [FINAL_BUG_FIX_PLAN.md](../../FINAL_BUG_FIX_PLAN.md). Kept for the detailed source analysis and acceptance matrices; do not use it as the current plan.

The consolidated execution order and updated engine evidence are in [FINAL_BUG_FIX_PLAN.md](../../FINAL_BUG_FIX_PLAN.md). Start there for future implementation. This document retains the detailed source analysis and acceptance matrices from the earlier pass.

For a hands-on AGS 3.6.3.17 investigation workflow for the unresolved cases, follow [COMPLEX_BUG_DIAGNOSIS.md](COMPLEX_BUG_DIAGNOSIS.md).

Investigated 2026-12-03 against checkout `b82878b`, following `AGENTS.md`, `README.md`, and `KNOWN_BUGS.md`.

This began as a source investigation and implementation plan. No gameplay fixes were made, and no historical report was marked fixed. The initial investigation did not perform an AGS build or game reproduction and did not find AGS Editor on PATH or running. A subsequent baseline check on 2026-12-03 located the installed AGS Editor 3.6.3.17, reproduced the room compilation error, and successfully compiled an isolated project copy after the prerequisite corrections described in section 2. Gameplay reproduction remains pending. Unless noted otherwise, line numbers below refer to the initially inspected checkout.

**Evidence levels:** **Source defect** means the incorrect assignment, missing branch, or state handling is visible in the code. It does not mean the historical report was reproduced. **Candidate** means the code offers a plausible mechanism but a saved-game reproduction is needed. **Unresolved** means the report or source note is insufficient to identify a cause. **Design/content** means the inspected behavior is intentional or content appears absent; do not invent a gameplay fix without establishing the requirement.

## 1. Grouped report coverage

Repeated register reports are grouped by mechanism. Vague crashes and save damage are not assumed to share a root cause simply because they happened during a sale.

| Group | Reports covered from KNOWN_BUGS.md | Investigation result | Order |
| --- | --- | --- | --- |
| R1: Register interaction phases | Key-jangling; drawer fails to open; locked register; transactions that require waiting for timeout | Source-supported input/state defect; exact stuck sequence needs runtime confirmation | First gameplay fix |
| R2: Register slot ownership and cleanup | Missing/vanishing change; five-bill limit; denominations unavailable after timeout; drawer does not refill | Source defects in slot allocation and cleanup; five bills/nine coins are shared display capacities, not denomination stock | With R1 |
| R3: Customer tender and arithmetic | Negative register; $6.25 sale with only $5 shown; some blocked transactions | Source defect: tender amount and displayed money can disagree. Random $5 tender can also be below the price | After R2 |
| R4: Register upgrade | Upgrade does not dispense change automatically | Design: upgrade dialogue promises a display of the correct amount, and code implements that | Verify with R1–R3 |
| B1: Bagel order, price, and inventory | Purchased cream cheese cannot be added; plain-bagel response; PB+J overflow/blank choices | Several source defects; layout mechanism is a strong candidate | After register |
| B2: Cooking and ingredients | Missing cream-cheese blend action; unavailable blueberries/garlic/cheddar/nutmeg | Cooking pipeline and Mix button exist; missing ingredients appear to be unfinished/absent content | Small verification task |
| S1: Specials | Unspecified specials bug | Actual nearby special-bagel defects found, but the historical report is too vague to identify which one it describes | After B1 |
| F1: Buns and hot dogs | Unlimited buns when eating; developer's warning about hot dogs | Source defects in depletion and sale consumption; warning's full scope remains unknown | Small independent fix |
| T1: Tutorial ownership | Speaking to passerby before opening menu breaks tutorial | Candidate: shared conversation state survives into tutorial continuation | Bounded reproduction |
| N1: Su Chin/Andrus progression | Disappearing after motel-office visit on day two; cannot speak while looking for cat | Candidate: room cleanup, plot-gated respawn, and interaction gates disagree for some states | Larger-model handoff |
| N2: Melanie/Laura schedule | Daughter at ex-husband's home but can be taken to school; Saturday pickup inconsistency | Source inconsistencies found; exact historical sequence unresolved | Larger-model handoff |
| M1: Movement and scaling | Stuck at right boundary; occasional full-size walking characters | Right-edge travel walkway lock fixed in seeded tests and passed a no-cart playthrough check (see `KNOWN_BUGS.md`). Full-size walking characters remain unresolved; custom collision and scaling state need room-specific reproductions | Larger-model handoff |
| C1: Intermittent crashes | Melanie serving three customers; occasional scripting error; too_many_active_buttons; shop-closing “fatality” | Unresolved. Animation cleanup is a lead, not a proven common cause | Larger-model handoff |
| U1: Other weak reports/notes | Georgetonian unspecified problems; damaged save; unspecified day-two endings; Kyam sellRandom; Bramford askabout; gray sale button; possible Vinny unlock | Separate triage below; no defensible blanket fix | Evidence first |
| G1: Existing basilica guard | “Character not in room” source note | Existing guard places Rebecca before animation/waypoints; adequacy unverified | Regression only |

## 2. Establish a reproducible baseline before implementation

1. Use AGS **3.6.3.17** for the current investigation; 3.4.0 is the historical target documented in `README.md`. Record editor/engine version, commit, local changes, and initial compiler output. Keep generated files and local editor state out of patches and preserve existing workspace changes.
2. **Compilation baseline verified on 2026-12-03:** AGS reproduced `room1.asc(131): Undefined token 'SetGlobalInt'` with `EnforceObjectBasedScript=True`. Setting it to `False` restored the legacy API used throughout the scripts. The next build exposed an unterminated string at `CustomFunctions.asc:9451` and a parse error at `GlobalScript.asc:739`; removing the duplicated string suffix and the premature closing brace at `GlobalScript.asc:667` resolved them. The corrected isolated project copy compiled with exit code 0 and event-handler warnings. See [the baseline record in KNOWN_BUGS.md](../../KNOWN_BUGS.md#baseline-room-compilation-undefined-setglobalint-2026-12-03). This verifies compilation, not gameplay or any historical runtime-crash fix.
3. Make fresh-game checkpoints before a sale, before the first tutorial menu, before Andrus's day-two motel visit, and before Melanie's Saturday morning. Keep test saves outside committed game assets. Record exact steps and state for each failed scenario.
4. Add temporary diagnostics only where needed: sale item/price/tender, register phase and slot occupancy, selected customer/queue, plot flags, day/time, and character room. Remove or disable diagnostics before shipping.
5. Compile the whole project after each script or project-file patch and play through the affected flow. Historical reports remain unverified until reproduced; mark fixed in `KNOWN_BUGS.md` only after the corresponding game validation passes.

### W1. Review and resolve event-handler warnings

**Status (2026-12-03):** warnings were observed during the successful AGS 3.6.3.17 baseline build, and the examples below were checked against script bodies and project event assignments. No event links were changed during this review, and gameplay impact remains unverified. A successful build does not establish that every interaction is connected correctly. These findings do not establish a cause for any historical gameplay report.

| Warning / affected area | Source finding | Disposition and validation |
| --- | --- | --- |
| Room 1: unlinked `room_LeaveLeft` / `room_LeaveRight` | Both functions are empty. | Harmless unused-code candidates. Remove only after confirming there are no callers or intended edge events; recheck character selection and room exit. |
| Unlinked numbered button handlers: `Button6_OnClick`, `Button9_OnClick`, `Button16_OnClick`, `Button17_OnClick`, `Button27_OnClick` | These functions are assigned to other controls: `ssItembutton`, `btnConfirmLoad`, `btnDeleteLoad`, `btnCancelLoad`, and `rm_cancel`, respectively. The similarly named numbered buttons have no assignment. | The warnings alone do not show that these actions are broken. Inspect the old controls and test the existing superstore, load/delete/cancel, and menu-cancel actions before renaming handlers or removing obsolete controls. Do not attach handlers to the numbered buttons based on naming alone, especially the save-deletion handler. |
| `StandImage_OnClick` is unlinked | The function opens `gStand_Gui`, but `StandImage` has no click handler assigned. | Candidate missing interaction. Test the stand-image click and intended route to the stand interface; connect it only after establishing the intended behavior. |
| Room 28: unlinked `room_FirstLoad` / `room_Leave` | First-load code resets `villainy`; leave code restores George's view and walking speed. | Prioritize the state-restoration candidate. Reproduce entering, interacting, leaving, and returning; inspect existing room hooks before adding or moving cleanup. The first-load reset may be redundant with default initialization. |
| Missing `step2_OnClick` / `step3_OnClick` on `gMake` | The assignments reference absent functions, while `confirmbox_OnActivate` and `typebox_OnActivate` advance the sale through text entry and update the step graphics. | Possible obsolete assignments, not proven missing sale logic. Complete a normal sale and the Georgetonian shortcut; test the step controls at each stage before removing references or implementing click behavior. |
| Other missing handlers: GUI background clicks, Soymilk / bSoymilk / Cookbook interactions, `cEgo` interactions, and Room 35 Region 3's walk-off event | The build reports assignments to functions that are absent, including `Slider_Coffee_OnCha`, which differs from the existing slider-change handler. | Review each event's owner, signature, current input path, and intended behavior. Test reachable interactions and classify stale references separately from missing behavior. Do not connect a GUI background-click event to a slider-change handler merely because their names resemble one another. |

**Fix and validation order.**

1. Capture the complete warning list from the current build, with each event's owning room, GUI, control, inventory item, or character. Preserve local editor changes and use an isolated copy for diagnostics when needed.
2. First exercise the stand interface, Room 28 transitions and George's state, and a complete sale, including the text-entry stages and Georgetonian shortcut. Record expected and actual results plus any runtime error/stack.
3. Resolve confirmed missing connections with focused patches. Remove stale assignments, empty unused functions, or obsolete controls only when their lack of purpose is established. Preserve handlers already used by other controls; avoid adding empty stubs solely to suppress warnings.
4. Rebuild the entire project after each patch and exercise the affected interaction, its next use, and save/load where relevant. Compare the resulting warnings with the captured list. Record any remaining warning with an explicit disposition rather than treating it as fixed.
5. Update `KNOWN_BUGS.md` with reproduction and validation for confirmed gameplay defects. Keep compilation-warning cleanup distinct from gameplay fixes and from the historical register, progression, or crash reports.

**Acceptance:** every original warning has a documented resolution or reason to retain it; confirmed missing interactions work through the intended input path; existing linked actions continue to work; the full project compiles and the affected flows pass manual validation. This review has not yet met those runtime acceptance criteria.

## 3. R1–R4: Repair the register as one related group

### R1. Separate opening, animation, cash handling, and checkout

**Evidence.** `GlobalScript.asc:14291–14317` uses `cranked` and the current lock **sprite** to decide whether a click opens the drawer or checks the answer. Any click that fails the opening condition immediately enters the answer-checking branch, even while the drawer is opening. It can call `Botch()` before cash handling is ready. `kaching()` starts the key animation at `1083–1160`; the repeated update changes cursor/animation state and clears `cranked` at `3024–3095`. A second key input path exists at `3175–3188`. `cr_Drawer_OnClick` at `14583–14603` also uses a sprite as its checkout gate. These are overlapping input paths with no explicit ready-to-checkout phase. This supports the reported timing sensitivity; it does not prove every locked-drawer report has this cause.

**Fix steps.**

1. Reproduce with single, early, held, and rapid repeated clicks during key drop, key swing, drawer slide, and customer-money slide. Record which path calls `Botch()` or checkout early.
2. Introduce one explicit register phase shared by lock, drawer, and key-cursor handlers: entering, ready to open, opening, handling cash, closing, inactive. Let animation completion advance the phase; do not infer phase from sprite IDs.
3. Ignore clicks during transitions. Allow checkout only during handling cash. Ensure a held mouse button cannot repeatedly open or complete the transaction.
4. Route both checkout entry points through the same validation and permit exactly one checkout per sale.
5. Reset the phase through the shared cleanup in R2 on success, timeout, exhausted-stock abort, and leaving the sale.

**Acceptance:** rapid clicks never botch or settle a transaction during opening; each character can finish a normal sale and begin the next one; timeout always returns control.

### R2. Fix allocation and reset all transient state

**Evidence.** Arrays are five bill slots and nine coin slots (`GlobalScript.asc:92–103`). Bill handlers at `14357–14446` count occupied entries among slots 0–3 and use that count as an index. Coin handlers at `14486–14579` repeat the error over slots 0–7. Counting is not equivalent to finding an empty slot after money is removed out of order. For example, occupancy `[1,0,1,0,0]` chooses slot 2 and overwrites an existing bill, while still increasing `changeclimbing`. A small PowerShell trace of that algorithm confirmed this collision; it was not an AGS runtime test.

The repeated update hides **all bill denomination controls** when slot 4 is occupied and **all coin denomination controls** when slot 8 is occupied (`3191–3213`). Thus “five of one denomination disappeared” must not be implemented as a denomination-refill bug: the code represents shared display capacity. Visibility also incorrectly equates “last slot occupied” with “all slots full.”

Normal closing clears arrays at `3155–3170`. Timeout at `3831–3852` hides the GUI without doing that cleanup. `kaching()` leaves occupancy resets commented out (`1089–1100`), and payment setup writes only some slots. Exhausted-stock abort in `CustomFunctions.asc:3934–3954` likewise hides the register. Stale occupancy therefore survives abnormal endings. Dime/nickel/penny handlers also set a slot to 1 and increment it again; this is inconsistent bookkeeping, though existing fullness checks only test `>0`.

**Fix steps.**

1. Replace each count-based allocator with a bounded search for the first free slot, including the final slot. If no slot is available, do not alter the amount or overwrite a control.
2. Use one occupancy convention and one helper per bill/coin operation. Change amount and occupancy together; removing an invisible/already-empty control must have no effect.
3. Derive full/available state from all slots. Preserve the existing five-bill/nine-coin interface initially; it is not persistent stock. Any expansion is a separate design change.
4. Create one cleanup operation that clears both arrays, money-control visibility/positions, running totals, `exacting`, phase/animation flags, and upgrade amount label. Call it at transaction initialization **before tender is populated**, and on every exit, including timeout and last-item failure. Do not reset tender slots after constructing them.
5. Keep register-local helpers in their owning module. If `CustomFunctions` aborts need access, use an AGS-compatible imported/exported helper or a single global cancellation entry point; do not duplicate array resets across modules.

**Acceptance:** add three bills, remove the middle bill, then add another; no existing bill disappears and the total matches visible money. Repeat with coins, final-slot removal, mixed denominations, five bill slots, and nine coin slots. Fill the slots, time out, and start a new sale: all money controls work. Repeat after a last-item botch and after loading a save.

### R3. Generate valid tender and keep arithmetic consistent

**Evidence.** Payment setup around `GlobalScript.asc:1775–1793`, `1827–1845`, and `2685–2703` chooses $5/$10/$20 or rounded/exact tender without a general guarantee that tender covers the price. `payup()` at `1016–1078` displays at most $5 for **every** amount above $4. `exactchange()` at `773–819` has bill decomposition only below $6.

Concrete source trace: for a $6.25 sale, the round-up branch sets `billvalue=7`, but `payup()` draws $5. `changeclimbing` starts at $7 and the answer is $0.75. Taking all visible bills leaves $2, so the normal remove-payment/add-change flow cannot reach $0.75. Separately, choosing the unconditional $5 tender creates a negative answer. These are real arithmetic/representation defects; they do not establish persistent wallet corruption.

**Fix steps.**

1. Centralize tender selection/decomposition for all three payment entry paths, including Georgetonian's skipped preparation step. Always select tender greater than or equal to the sale price.
2. Decompose tender into denominations whose total equals the recorded amount and fits the available controls. Ensure exact tender is representable; otherwise choose a supported rounded payment. Define a supported maximum price/tender rather than silently truncating it.
3. Use integer cents for register calculations and comparisons, converting at the existing price/UI boundary. Keep this change local instead of migrating every financial variable at once.
4. Keep successful checkout, timeout, retry, and “keep the change” bookkeeping consistent; verify money and sales records update once.

**Acceptance:** sales at $0, $0.01, $0.99, $1, $4.99, $5, $5.01, $6.25, and prices above $10/$20; rounded tender and exact tender; all three characters and newspaper sales. Sum displayed money and compare it with tender and requested change. No negative requested change or impossible answer.

### R4. Verify the upgrade; do not add automatic dispensing

`GlobalScript.asc:9230–9231` explicitly promises to **display the correct change amount** and save the player doing the math. `3015` displays `gm_changeamt`; `1798` and `2708` also fill the old answer box. Automatic dispensing is not the stated behavior in this checkout.

1. Verify purchase/battery prerequisites and upgrade persistence on fresh and saved games.
2. Confirm the correct amount appears after opening and is cleared between sales, retries, and timeouts.
3. If this works after R1–R3, classify the automatic-dispensing complaint as an expectation mismatch for this version. Do not mark it fixed by adding a new feature.

## 4. B1: Make bagel orders consistent through the whole sale

**Source defects and consequences.**

- `CustomFunctions.asc:5101–5108` initializes a cream-cheese buyer's order as a plain bagel at the plain price. The accepted **store-bought** branch at `4054–4057` calls `Make()` without changing that identity or price. This directly explains the plain-bagel preparation and charge despite the customer accepting cheese.
- Accepted homemade-cheese branches change the item, but do not consistently change `saleprice`; some decrement `vcheese_remaining` while ordering (`4027`), and checkout can decrement it again (`GlobalScript.asc:1329`). Checkout tests **`cream_remaining`** instead of `creamcheese_remaining` at `1330`. The toast branch also decrements homemade cheese (`CustomFunctions.asc:4115`). These require coordinated fixes, not just adding the missing store-bought assignment.
- Lox and PB+J handlers set long sale identities and consume toppings at order time (`4178–4179`, `4212–4213`). `Make()` has no matching phrase setup for those identities, and `checkout()` has no corresponding settlement branch. They can retain a previous preparation phrase and fail to settle money/bagel stock correctly.
- `GlobalScript.asc:1662–1739` inserts full item names into two labels with `[` as the row separator. `Game.agf` defines `confirm_ac` as 118×28 and `confirm_bd` as 114×22. Long topping names can wrap into the next choice's space. This strongly supports overflow, but the reported blank choices need visual reproduction. For menus of at least four entries, the code also reads `Menu.Items[4]` without first requiring five entries (`1720–1725`); validate the four-entry case before deciding whether it errors in AGS.

**Fix steps.**

1. Define the finalized order once: base bagel, accepted topping, quoted total, and selected topping stock. Use that same order for preparation, quiz choices, change calculation, checkout, and sales records. Keep IDs/logic separate from short display labels where practical.
2. Correct the store-bought acceptance identity and set `saleprice` to the accepted total for all topping/toast variants. Plain fallback retains plain pricing.
3. Consume ingredients in one place on successful checkout. Explicitly define botch waste once; remove ordering-time consumption and fix the wrong cream variable and toast decrement. A timeout must not silently consume a topping twice.
4. Add complete Make/checkout handling for PB+J and lox, including bagel stock, money, counters, and preparation text. Initialize preparation text per order so unsupported identities cannot reuse stale text.
5. Use compact quiz labels such as “PB+J bagel,” while retaining the full order internally. Make four choice areas fit the selected font; preserve the A/B/C/D answer mapping. Guard menu indexes by actual item count.
6. Update sold-item notification text to describe the topping; the current cream-cheese settlement still says “plain bagel.”

**Acceptance:** purchased cheese only, homemade only, both stocks, one unit remaining, no cheese, free/paid cheese, accepted/rejected price, plain fallback, and retry/timeout. Each successful sale charges the quoted amount and consumes one bagel plus the appropriate topping once. Test toast, PB+J, and lox in consecutive orders with menu counts 1–5 and every quiz position. Verify the longest names visually.

## 5. F1 and S1: Small inventory and specials fixes

### F1. Stop bun underflow and consume buns on hot-dog sales

**Evidence.** `GlobalScript.asc:10411–10418` decrements `buns_remaining` without checking stock. The inventory cleanup block at `4926–4937` removes exhausted bagels and other items but has no equivalent bun removal; the Buns inventory item can remain usable at zero. Another eat can push stock negative, and hot-dog availability uses `!=0` in multiple places (`4973`, `10437`, and customer handlers). Negative stock can therefore count as available. This explains an unlimited-use mechanism, without proving the exact historical player's sequence.

All hot-dog checkout variants at `1371–1429` decrement hot dogs but omit buns; eating a hot dog at `10440` does decrement both. This is another concrete conservation defect and a possible part of the broader hot-dog warning.

1. Require positive bun stock before eating or preparing a hot dog; remove the bun inventory token at zero. Apply the same positive-stock rule to sale menu and customer checks.
2. Consume one bun for every successful hot-dog sale, regardless of topping. Handle failed preparation/waste according to the chosen sale policy.
3. Normalize exhausted stock safely and check old saves containing a retained token or negative count.
4. Validate by eating the final bun, trying again, buying a new pack, and selling every hot-dog variant with one bun remaining. Confirm counts, menu availability, and nutrition stop changing when stock is exhausted.

### S1. Fix identified special-bagel defects after reproducing them

**Evidence.** The historical “specials bug” has no described behavior, so these findings are not claimed as its proven cause:

- `CustomFunctions.asc:5115–5141` compares the buyer's limit with `Bagel_PlainPrice` instead of the selected special's `saleprice`.
- `GlobalScript.asc:1348–1353` credits `Money` with `spc1BagelPrice` for special batch 2 while accounting records use `spc2BagelPrice`.
- Batch routing at `GlobalScript.asc:12100–12114` repeats comparisons against `spcBagels1.Name` in branches for batches 2–4. Existing-name restocks can be routed into the next empty slot or the wrong batch rather than their matching slot.

1. Reproduce with deliberately different prices for batches 1 and 2, and with two to four distinct recipes. Record the exact “wrong price” or “duplicate batch” behavior.
2. Compare affordability against the chosen special's price and settle that same amount everywhere.
3. Restock by checking **all existing matching names first**, then selecting an empty slot, otherwise rejecting a fifth distinct recipe. Keep quantity, name, graphic, and inventory token together.
4. Verify each batch independently, remake batches 2–4 while another slot is free, fill all four slots, and attempt a fifth recipe. Update the ledger with the specific newly reproduced defects, not a blanket “specials fixed.”

## 6. B2: Verify cooking instructions and classify missing content

The homemade-cheese pipeline exists: boil four milk plus two buttermilk (`GlobalScript.asc:12193`), strain the resulting dairy fluid (`12318`), mix curds with one salt (`12261`), then chill (`12228`). The Mix action is `Button20_OnClick`; `Game.agf` binds the button to that handler. A missing action named “Blend” is not established as a defect.

1. Play the recipe using the actual UI, checking quantities and intermediate inventory after each step. Confirm the Mix graphic/action is understandable and accessible.
2. If only instructions disagree, correct the recipe/help text or label. If the UI cannot invoke the bound action, record that exact failure before changing cooking logic.
3. Search of scripts/project definitions found blueberry image source paths but no corresponding named blueberry recipe/vendor implementation; garlic/cheddar matches were dialogue/trivia, and nutmeg had no matching implementation. Treat this as evidence of absent/unfinished content, not proof that every asset is unreachable.
4. Check the in-game recipe book against vendor inventory. Remove misleading promises or identify unsupported recipes explicitly. Adding ingredients, stock, art, and recipes is a separate content task with licensing review for new assets.

## 7. T1: Bounded tutorial reproduction and fix

**Candidate.** The tutorial uses globals 100/101/107, a room-local `timtrod`, timers, and shared conversation variables. The initial conversation explicitly sets `salebuyer="Tim"` (`room5.asc:359–360`). After the menu closes, continuation at `301–310` reopens dialogue and manipulates Tim's graphics but does not reestablish that conversation owner. A passerby conversation can change the shared owner. The menu gating at `GlobalScript.asc:4223–4230` and the reminder at `room5.asc:248–254` do not constitute an isolated tutorial state machine.

1. Start fresh as Andrus; at the menu prompt, talk to a passerby, finish that dialogue, then open/close the menu. Compare with the uninterrupted tutorial, including low/high/normal paper prices.
2. Trace tutorial flags, timer 11, `salebuyer`, `Customer`, and active GUI. Confirm whether the failure is wrong conversation ownership, a lost timer, or a menu/plot-state transition.
3. Reestablish Tim's conversation state explicitly at each tutorial continuation and make transitions independent of incidental NPC dialogue. If necessary, defer unrelated conversations during the narrow continuation window.
4. Verify tutorial completion and its first customer/paper sale, plus leaving/reentering and save/load at each prompt.

Stop after this focused trace if the failure still depends on wider timer/GUI behavior; hand it off with the saved state. Do not rewrite every tutorial based on the historical excerpt.

## 8. Investigations deliberately stopped for a larger model

These need deeper state tracing or in-game evidence. The source locations below are starting points, not claimed root causes.

| Case | What was learned / why unresolved | Next investigation and required evidence |
| --- | --- | --- |
| **N1: Su Chin disappears / cat-search interaction** | `room7.asc:781–783` moves her to room 1 on every exit. Exterior respawn at `63–69` requires plot 101 >= 13, daytime, and George absent. `GlobalScript.asc:4651–4676` has separate odd-numbered plot-state visits at the stand; `room7.asc:571` onwards has distance/plot-dependent broom talk. The pre-13 plot states and office round trip need tracing together; absence might also be intended schedule behavior. | Save before entering the office on day two; log 101, 106, 11, 26, 426, `kickedout`, time, Stand/George/Su Chin rooms, position, transparency and view. Compare entry/exit with waiting outside and visiting the stand. Determine which state guarantees her return and which interaction advances the cat search. |
| **N2: Laura's school/weekend/custody inconsistency** | Saturday pickup is started by a room-entry timer (`room2.asc:127–129`, `437`), while ordinary school/house placement lacks weekday guards (`84–96`, `room38.asc:38–43,86–90`). `mel_lostcustody` also represents a weekend visit (`room2.asc:321`), and menu closing can move Laura to the door at any 7 a.m. (`GlobalScript.asc:4233`). Bus midnight resets are duplicated (`12511–12535`, `12616–12635`); school travel also has inconsistent clock values (`CustomFunctions.asc:9488` sets 4 p.m. but `milhour=15`). These are real inconsistencies, but which causes the reported sequence is not established. | Capture Friday evening through Saturday pickup, with school travel/menu closing and room reentry variants. Trace custody/weekend state, `melplot`, `SchoolTalk`, pickup flags, day/time and Laura's room. Define the intended schedule first, then give location/custody a single authoritative transition and use consistent clock conversion. |
| **M1: Screen-edge movement lock** | Movement manually modifies coordinates against walkability in `GlobalScript.asc` roughly `3880–4047`; room exits and masks are separate. The report gives no room/character, and a generic clamp could break legitimate exits. | Get exact room, character, x/y, viewport, direction, cart state and walkable mask. Trace the last valid position and first failed left movement. Fix that collision/exit transition and verify both directions in that room before generalizing. |
| **M1: Full-size walking NPCs** | NPC spawn paths assign different automatic/manual scaling at `GlobalScript.asc:5065–5294`; many room scripts also set scaling. No reported NPC/room is identified. | Record NPC ID, room, spawn path, `ManualScaling`, `Scaling`, view and room walkable-area scale. Compare repeat spawns and room transitions. |
| **C1: Animation-button crash / Melanie three-customer crash** | Both may involve animation lifetime, but that relationship is unproven. Bus cleanup explicitly mentions preventing “too many buttons animating” (`GlobalScript.asc:12603–12607`). `TalkPop`/`StopPop` animate multiple GUI controls (`CustomFunctions.asc:1109–1127,1250–1261`); hiding a GUI alone is not evidence its animations have stopped. | Capture exact AGS error/stack, executable/build, room, character, queue and visible/animating controls. Reproduce repeated sales, timeout, menus and bus trips separately. Inspect the AGS 3.4 animation lifecycle/limit before adding explicit cleanup at the proven leaking path; do not raise limits as a guessed fix. |
| **C1: Shop-closing “fatality” note** | `CustomFunctions.asc:9758` says it seemed fixed; the surrounding code involves concurrent player/lockup animation and room state. No error text or current reproduction exists. | Stress closing during NPC approach, exhaustion and room transitions; record the stack if it fails. Retain existing guards unless a new reproduction shows the problem. |

The **tutorial case T1** is also a handoff candidate if the bounded reproduction above does not isolate it. These are the cases that were too entangled to finish confidently in this pass; the following table instead lists reports that primarily lack information.

## 9. Reports needing evidence before a fix can be planned

| Report/note | Current disposition | Smallest useful next step |
| --- | --- | --- |
| Georgetonian problems beyond register symptoms | Its special checkout route is confirmed, but the original report identifies no separate failure. | Include newspapers in R1–R3 regressions; obtain exact delivery/preparation/quantity failure before opening a separate fix. |
| Save “completely screwed” after register bug | Stale register state is visible in code; damaged save serialization is not established. | Keep the original save, compare load before/after sale or timeout, and distinguish a saved stuck transaction from unreadable/corrupted data. |
| Unspecified second-day game endings / occasional scripting error / unidentified second tutorial issue | No actionable trigger or error. | Collect the last working save, full AGS error/stack, room, character and preceding action; do not assume these duplicate N1 or C1. |
| `Kyam.sellRandom()` note | `CustomFunctions.asc:7491–7504` calls `Spin()` before `sellRandom()`. No Kyam-specific root cause found. `Spin()` at `5563–5577` caps selection at index 13 for menus >=14 even though dispatch supports index 14; that can omit a fifteenth menu item, but does not explain the note without more evidence. | Reproduce Kyam with 1, 2, 3 and large menu counts; log `dice`, menu count, selected item and customer. Fix an observed dispatch failure locally. |
| Bramford “askabout” note | `GlobalScript.asc:628` is commented debug setup for the Permits topic, not a failing implementation or reproduction. | Reproduce asking Bramford about Permits with/without a permit and for each relevant character; capture selected topic and dialogue result before tracing `AskOnly.asc`. |
| Gray sale button still works | No specific GUI/control or setup in report. | Identify button, distinguish disabled graphic from `.Enabled`/`.Clickable`, then align appearance with the actual allowed action. |
| Possible Vinny unlock after Melanie ending | No clear expected unlock rule or observed save state. | Record ending type and before/after unlock/progress values; compare with intended progression before changing score persistence. |
| Basilica “character not in room” | `room2.asc:815–826` already places Rebecca in room 2 before animation and waypoints. No evidence that removing/changing this guard improves anything. | Regress early wake/return from basilica as Melanie and capture an exact new error if present. |
| Broad hot-dog warning | F1 and hot-dog rejection fallthrough are concrete leads, not an exhaustive diagnosis. | Test Logan's and other characters' supported hot-dog paths after F1; record any remaining distinct behavior. |

### Hot-dog rejection source note: a focused follow-up

`CustomFunctions.asc:4655–4656` notes `Make()` appearing after a declined expensive order. Rejection branches such as `4619–4623` call `StopPop()`/`customerbreakaway()` without returning, and execution can reach `Make()` at `4655`. `Make()` does check `gDialog.Visible` (`3632–3633`), so the actual symptom depends on dialogue animation/visibility timing. This is a strong fallthrough candidate, not a completed runtime diagnosis.

1. Reproduce with unaffordable toppings and force both refusal/plain-fallback branches.
2. Return an explicit accepted/plain/cancelled outcome from topping negotiation; terminate cancelled orders before preparation and queue advancement can run again.
3. Confirm refusal consumes no stock, opens no preparation GUI, and advances the queue once; plain fallback makes exactly one plain order. Include missing-topping and free-topping cases.

## 10. Suggested patch sequence and completion criteria

1. **Baseline and warning review:** compilation prerequisites are corrected and an isolated AGS 3.6.3.17 build succeeded. Complete W1's event-handler triage, starting with the stand interface, Room 28 transitions, and sale flow; preserve existing shared-handler assignments and validate each cleanup or repaired connection in the game.
2. **Register lifecycle:** R1 input phases and R2 allocation/cleanup together, followed by consecutive-sale and timeout regression runs.
3. **Register amounts:** R3 shared tender generation and cent arithmetic; verify R4's documented display behavior. Recheck all character and newspaper payment paths.
4. **Small inventory patch:** F1 bun exhaustion and hot-dog consumption; include old-save recovery checks.
5. **Bagel patch:** B1 order/pricing/consumption plus PB+J/lox preparation and UI; then S1 special-bagel price/restock corrections as a separate focused patch.
6. **Targeted interaction patch:** reproduce T1 and hot-dog refusal fallthrough; implement only the cause established by each trace. Verify B2 cooking/content separately.
7. **Deeper investigation:** hand N1, N2, M1 and C1 to the larger model using the evidence checklist above. Keep information-poor U1 reports open until their required evidence exists.
8. **For each completed fix:** full AGS compile, affected playthrough, save/load and next-interaction check; add exact expected/actual behavior and validation to `KNOWN_BUGS.md`. Include screenshots for choice layout changes and identify any modified project/binary assets. Use DCO sign-off on commits.

Completion means each reproduced defect has a tested correction, duplicates are linked to that correction, design/content questions are explicitly classified, and unresolved cases retain their evidence requirements. This plan itself does not change any bug's runtime status.
