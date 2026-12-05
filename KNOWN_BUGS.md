# Known Bugs and Fix Status

This ledger collects historical player reports and notes found in the repository. Reports date mostly from 2013–2014. Most still await reproduction in this checkout. The [controlled gameplay diagnoses](#controlled-gameplay-diagnoses-2026-12-03) record the exact conditions reproduced for Su Chin and Laura.

## Reports from GitHub Issue 2

Issue: [Combined bugs collected on Steam](https://github.com/gondur/cartlife_src/issues/2) (still open when reviewed). The issue links the reports below. Its commenter asks for individual, detailed bug reports; no fix is recorded there.

| Bug / report | Report details | Status |
| --- | --- | --- |
| Cream Cheese cannot be added | [Steam discussion](https://steamcommunity.com/app/233390/discussions/0/630800447122568723/): As Vinny, a player had purchased cream cheese and carried it during sales. Accepting a customer’s request still charged for a plain bagel, and the player could not apply the cheese. A reply calls this a bug and says it would not be fixed. | Reported; current behavior and fix status unverified. |
| Upgraded register does not make change automatically | [Steam discussion](https://steamcommunity.com/app/233390/discussions/0/846960628352578130/): A player says the upgraded register still required manual change-making, including in a new game. Replies also report too little cash in the drawer, a five-bill limit per transaction, and bills unavailable on the next transaction after timing out. | Alice promises a change display, and the player hands back the cash. The display and purchase were verified under [R4](#r3r4-customer-tender-and-register-upgrade). The reproduced cash and timeout defects are covered by [R1/R2](#r1r2-register-input-and-change-slots) and [R3](#r3r4-customer-tender-and-register-upgrade). |
| Missing change / Georgetonian papers | [Steam discussion](https://steamcommunity.com/app/233390/discussions/0/630800445757699911/): The original post broadly lists register upgrade, change, and Georgetonian problems without reproducing steps. | Reported; specific cause and fix status unclear. |
| Change vanishes from register | [Steam discussion](https://steamcommunity.com/app/233390/discussions/0/846963165547891649/): A player says drawer change disappears while making change for a customer. A reply reports that switching denominations worked and speculates the game rejects inefficient combinations. | The reproduced slot overwrite and timeout carryover are fixed under [R1/R2](#r1r2-register-input-and-change-slots). The reported denomination workaround remains unverified. |
| Character disappears; interaction unavailable | [Steam comment](https://steamcommunity.com/app/233390/discussions/0/630800445757699911/#c540733523835423941): A player says Su Chin disappears after Andrus enters and exits the motel office on day two, preventing progress. Another linked [comment](https://steamcommunity.com/app/233390/discussions/0/810923021692004699/#c810924134009413301) mentions being unable to talk to the woman outside while looking for Mr. Dombrovski. | The motel office sequence is **fixed** in the seeded [N1 test](#su-chin-disappears-during-the-cat-search-n1). The separate Mr. Dombrovski report remains unverified. |

A comment in the register thread suggests waiting for the register key’s dangling animation to stop before clicking, or clicking at its final dangle. Treat this as a historical player workaround, not a verified resolution.

## Additional Source-Code Notes

These comments are leads for later review, not proof that a defect remains in the current build:

- `cartlife/CustomFunctions.asc:4656` — says the `gMake` screen still appears when a customer declines because the price is too high.
- `cartlife/CustomFunctions.asc:7498` — flags a possible issue around `Kyam.sellRandom()`.
- `cartlife/CustomFunctions.asc:9758` — describes a “fatality” bug as seeming fixed in an April 30 update, while retaining the note. This is the only explicit source comment suggesting a fix; it is not runtime-verified.
- `cartlife/room2.asc:816` — has a guard related to a reported “character not in room” issue at the basilica. Whether this fully resolves the report is unknown.
- `cartlife/GlobalScript.asc:628` — commented debug code references a bug in Bramford’s “askabout” behavior.
- `cartlife/GlobalScript.asc:14290` — labels a section as the “key-jangling bug.” The Steam thread offers a timing workaround, but the source comment does not state that the bug was fixed.

## Confirmed Project Fixes

The project history documents AGS 3.4 compilation and a 32-bit color change for modern display compatibility. These are project/build improvements, not confirmed fixes for the gameplay reports above. The original issue discussion leaves the gameplay reports open. Fixes verified in this checkout are listed below.

### Baseline room compilation: undefined `SetGlobalInt` (2026-12-03)

- Build: this checkout, project version `0.0.0.1`, AGS Editor `3.6.3.17`.
- Reproduction: compile an isolated copy of `cartlife/Game.agf` with `EnforceObjectBasedScript=True`. AGS fails to save `room1.crm` with `room1.asc(131): Undefined token 'SetGlobalInt'` and exits with code 1.
- Expected: the room compiles with the legacy global-integer functions used throughout the game available.
- Cause and change: object-based scripting enforcement hides the legacy API declarations. Set `EnforceObjectBasedScript=False` in `Game.agf`, restoring the existing engine functions and shared global-integer storage without changing room logic.
- Additional baseline blockers exposed by the first rebuild: `CustomFunctions.asc:9451` had a duplicated `"); blab1();` suffix causing an unterminated string, and `GlobalScript.asc:667` prematurely closed the Vinny startup branch, placing the later public-startup `if` outside `game_start`. Removed the duplicated suffix and the extra closing brace.
- Validation: an isolated copy of the updated project compiled successfully with AGS `3.6.3.17` (exit code 0); room 1 saved successfully. AGS still reports event-handler linkage warnings, including missing and unlinked handlers, which are outside this build fix. Runtime character-selection validation is pending; this is a verified compilation fix, not a verified gameplay fix.

## Updating This Ledger

When a report is reproduced or fixed, add the game version/build, steps to reproduce, expected and actual results, and the validating test. Change a status to **Fixed** only after the fix is verified in the game; record workarounds separately.

## Controlled gameplay diagnoses (2026-12-03)

An isolated copy of revision `2e90c20` compiled in AGS 3.6.3.17 with existing event-handler warnings. Temporary builds ran on the Windows 3.6.3.17 engine with separate save directories, simulated input, accelerated updates and scripted starting states. These diagnostic runs establish what happens *from those states*. All comparison changes were confined to temporary copies. The N1 entry below also records the later fix and its validation.

### Su Chin disappears during the cat search (N1)

- **Trigger.** Start Andrus outside the motel at the missing-cat stage (global 101 = 8) with timer 14 armed for 1,200 updates, as in `room7.asc:185`. Wait for Su Chin to emerge. During office hours, enter the office before speaking to her, then immediately return. The driver invoked the existing doors in rooms 7 and 28.
- **Expected.** Andrus can still reach the conversation that advances the search to stage 9. That conversation requires Su Chin to be in Andrus's room (`GlobalScript.asc:5748`, `DialogRequesting.asc:1350`).
- **Observed.** In both office runs she was in room 7 at 11:31. The exterior exit handler moved her to room 1. She was still there on return and 1,250 updates later at 12:17, with the plot still at 8. In the stay-outside control she was still in room 7 at 12:17.
- **Cause for this sequence.** Stage 8 places her through a one-shot timer (`room7.asc:501`). Leaving the exterior removes her (`room7.asc:783`). Ordinary reentry only places her from stage 13 onward (`room7.asc:63`). The stage-8 timer has already fired. Both street exits also block departure at stages 8 and 9.
- **Change.** The motel keeps Su Chin outside once she appears and lets her follow Andrus after the conversation. The broom timer skips her during the search so it cannot interrupt her entrance or send her away. If she is missing and the entrance timer has stopped, her entrance runs again and restores access to the conversation.
- **Validation.** Game version `0.0.0.1` ran in the Windows AGS `3.6.3.17` engine from a seeded pre-entrance state. An early office visit preserved the countdown, and Su Chin finished her entrance at the usual spot. A later office visit and a save and reload both left her visible there. The normal conversation advanced to stage 9, Su Chin returned after a further office visit, and finding the cat advanced to stage 10 and reopened the street exit. A separate seeded run restored her entrance from the missing-character and stopped-timer state left by the original bug. A daytime return later in the story still placed Su Chin outside in her sweeping view and started her walk.
- **Fixed** in the seeded engine scenarios. The full playthrough checklist tracks validation from normal play.

### Closing Melanie's menu can bring Laura home during a weekend absence (N2)

- **Trigger.** Start Melanie at home on Saturday at 7:30 a.m. with `mel_lostcustody=true` and the tutorial over. Seth's weekend pickup sets this flag (`room2.asc:319`). House entry then places Laura offstage (`room2.asc:119`). Open and close the ordinary inventory menu.
- **Expected.** The menu preserves Laura's scheduled absence. **Observed.** Laura stayed offstage in room 0 when the menu opened at 7:31. Closing it at 7:32 placed her in room 2 with Melanie. The custody flag stayed true. Waiting until 7:32 without opening the menu left her in room 0.
- **Cause for this sequence.** The menu-close handler in `GlobalScript.asc:4233` checks the house and hour and unconditionally places Laura at the door. In a comparison build, guarding that assignment with the existing custody flag kept Laura offstage through opening and closing the menu.
- **Fix and validation (2026-12-04).** The menu-close placement now requires `mel_lostcustody==false`, matching the existing house-entry guard. The complete uninstrumented project compiled in AGS 3.6.3.17 with the existing event-handler linkage warnings. An isolated diagnostic copy of the current project invoked the existing menu branch to open and close it from a seeded Saturday 7:30 a.m. absence: Laura remained in room 0 and the menu returned to its closed state. A seeded Tuesday control with custody retained placed Laura at the usual door coordinates (370, 194) after closing. Both engine checks exited successfully with explicit PASS markers. Removing only the custody guard from the same diagnostic copy reproduced Laura returning to room 2 and triggered the explicit absence assertion, confirming that the check detects the original defect. Diagnostic setup and simulated input were confined to the temporary copy (`CartLife-N2-fix` in the local temporary directory).
- **Fixed** for the reproduced menu relocation in seeded engine scenarios. Actual pickup, save/load, and school travel remain natural-play checks below.
- **Remaining check.** The test seeded the post-pickup flag. Play through Seth's pickup and a normal weekday school morning, including the school dialogue. The cause of a missed Saturday pickup or any other clock or school-travel discrepancy remains open.

## Additional controlled investigations (2026-12-03)

Revision `2e90c20`, AGS editor/Windows engine 3.6.3.17. Full diagnostic builds compiled with baseline warnings. Runs used seeded states, direct calls to existing handlers, isolated save/config directories and dummy video/audio. Some dialogue pauses were shortened. The results establish the mechanisms below from those inputs. Normal UI playthrough, appearance and save/load verification remain pending. Comparison fixes exist only in temporary copies. See [the consolidated plan](FINAL_BUG_FIX_PLAN.md) for reproduction recipes, code anchors and acceptance checks.

| Case | Observed result and interpretation |
| --- | --- |
| R1 key timing | Second lock click before drawer completion entered `Botch`, with `drawerisslid=false`. Input handler sends a failed opening condition into answer validation. |
| R2 slot collision | Add three $1 bills, take the middle one, add $5. Occupancy became `[1,0,2,0,0]`, the third bill was overwritten, and running money was $7 while visible bills totaled $6. |
| R2 timeout | Five occupied bill slots survived timeout. The next $1 tender retained occupied slot 4 and its denomination controls stayed hidden. |
| R3 tender | For $7 tender against a $6.25 price, taking every displayed bill left $2. `payup` displayed only $5. |
| B1a preparation crash | Exactly four menu entries with a transformed cream-cheese order crashed at original `GlobalScript.asc:1722`, `ListBox.Items: invalid index specified`. Four-entry plain-order and five-entry topping controls passed. |
| B1b cheese order | Purchased-cheese acceptance retained `Plain Bagel` at $1 despite a $0.50 topping. Homemade acceptance changed identity, retained the $1 quote and consumed one cheese unit before checkout. |
| F1 bun exhaustion | Eating from quantity 1 left quantity 0 and its token. Another use produced -1 and incremented eaten count a second time. |
| H1 hot-dog refusal | Forced sauerkraut refusal and plain-fallback branches both removed the buyer from the queue and opened preparation. Neither branch terminates before the shared `Make` call. |
| Q1 full queue crash | With `queposition=10`, George's priority property admitted him beyond a ten-entry queue and crashed at `GlobalScript.asc:2966`, index 10 outside 0–9. A three-entry control admitted him safely. Natural arrival of that exact full state still requires a normal-game regression. |
| U2 gray sale button | With sale option 3 off, button sprite was 6779, Enabled/Clickable remained true, and its handler reached `Genericbuy`. |
| C1 cleanup traversal | Register lock animation stayed active after `button_anim_killer`. Resetting the inner control index for each GUI in a comparison stopped it. A separate probe started 562 button animations on 3.6.3.17 successfully. Historical animation-limit crash remains unverified. |
| C1 The Three | The original [Steam report](https://steamcommunity.com/app/233390/discussions/0/810919057059750128/) refers to “the three”. This likely identifies the named customer group. Seeded two/three-unit milk orders and direct checkouts completed with expected depletion. Historical crash remains unresolved. |
| C1 shop closure | Andrus closed successfully with an empty queue and one approaching queued customer. Historical fatality remains unverified. |
| M1 scaling lead | Forced `genericspawn` selection of Clarence already in room 36 changed ManualScaling from true to false. Scaling remained 42% after ten updates. Idle and guarded comparisons kept manual mode and 42%. Giant appearance remains unproduced. |
| T1 tutorial | Both seeded Tim and passerby-owner continuations armed/fired timer 11 and timed out. The harness set PaperPrice directly although updates derive it from Slider_paper. These runs establish no passerby-specific failure. |
| U3 menu selection | With 15 seeded menu entries, 1,000 Spin selections reached maximum index 13. Source caps it there. Reachability of a fifteenth menu entry needs checking against the 14-control menu UI. |

Some engine script errors returned process exit code zero. Diagnosis used the actual runtime error output and explicit completion markers. All statuses above remain investigation results pending implementation and acceptance validation.

## Additional Steam Search Results

Search reviewed: [Steam discussions search for “bug”](https://steamcommunity.com/app/233390/discussions/search/?q=bug&gidforum=810919057053650142&include_deleted=1). Steam reports 169 matching entries over 17 pages, with many duplicate matches from replies in the same threads. Pages 1–7 were reviewed; Steam rate-limited requests before pages 8–17 could be inspected. A retry on 2026-12-03 received the same rate-limit response, and the search index could not open page 8. The notes below include search-result excerpts where the full discussion could not be opened. These are historical reports and are not reproduced or current-status verified.

| Report | Details from search result or thread | Status |
| --- | --- | --- |
| Tutorial can be broken by speaking to a passerby | [Unofficial bugs list](https://steamcommunity.com/app/233390/discussions/0/810919057069154448/): A player says that, during the tutorial prompt to open the menu, speaking with a random person first can break the tutorial. The excerpt calls a second issue game-breaking but does not identify it. | Historical report; reproduction and fix status unknown. |
| Movement becomes stuck at a screen boundary | [So many bugs!](https://steamcommunity.com/app/233390/discussions/0/846955554656150061/): A player reports that in some areas, walking too far right prevents walking left again. The same excerpt mentions a “specials bug” without details. | Historical report; current behavior unknown. |
| Cream-cheese preparation and bagel ingredients | [Question and Bugs?](https://steamcommunity.com/app/233390/discussions/0/810919057070089761/): A player cannot find a blend action while trying to make cream cheese. [How can I make blueberry bagels?](https://steamcommunity.com/app/233390/discussions/0/810919691012545470/) has a reply claiming blueberries, garlic, and cheddar were unavailable for sale. These may be missing instructions or content as well as bugs. | Reports; cause and fix status unknown. |
| Occasional scripting error | [A wonderful game that is hampered by bugs](https://steamcommunity.com/app/233390/discussions/0/810919691027327302/): A player says the game occasionally stops working due to a scripting error; no error text or steps are included in the excerpt. | Historical report; details and fix status unknown. |
| Register can run negative, fail to open, or block transactions | [Registers go negative and often do not open](https://steamcommunity.com/app/233390/discussions/0/810922320228676011/) and [Register Bugs](https://steamcommunity.com/app/233390/discussions/0/810919057059750128/): Search excerpts describe registers not refilling, no change/bills, a locked drawer, and having to wait for a transaction timeout (reported as up to about 20 seconds) before backing out. Another player says a $6.25 coffee sale can leave them unable to back out when customers pay only up to $5. | Historical reports; overlapping register symptoms; current behavior and fixes unknown. |
| Register-related crash and inconsistent character state | [Register Bugs](https://steamcommunity.com/app/233390/discussions/0/810919057059750128/): Search excerpts report a crash while serving something to three customers as Melanie and a daughter appearing to be at the ex-husband’s home while still available to take to school. | Historical reports from a reply; steps and fix status unknown. |
| Second-day game-ending behavior | [Worth it?](https://steamcommunity.com/app/233390/discussions/0/810924134009675181/): A player says three attempts each ended in a game-ending bug before getting through the second day, without describing which bug. | Historical, unspecified report; not independently actionable yet. |
| Save state damaged by register bug | [What happened?](https://steamcommunity.com/app/233390/discussions/0/522730075460335396/): A search-result reply says a character save was “completely screwed” due to a cash-register bug; no steps are shown in the excerpt. | Historical report; exact corruption and recovery status unknown. |
| Hotdog bun quantity exploit | [I get drawn in too easy…](https://steamcommunity.com/app/233390/discussions/0/810920513823056704/): A reply says eating hotdog buns gave unlimited buns, describing it as one bug encountered in an otherwise completed Andrus playthrough. | Eating exploit fixed in seeded AGS 3.6.3.17 checks; see F1 bun exhaustion below. |

A separate register report, [What the bloody hell?](https://steamcommunity.com/app/233390/discussions/0/810920325486980993/), has a search-result reply advising players to wait until the key stops jangling before clicking. This agrees with the workaround already recorded above; it does not establish a code fix. The broader search contains many general complaints and duplicate replies without new reproducible details, so they are not listed as separate defects here.


## Additional Internet Research (2026-12-03)

The following sources add reports and diagnostic clues beyond the Steam threads above. They describe historical versions and have not been reproduced in this checkout.

| Finding | Evidence and diagnostic lead | Status |
| --- | --- | --- |
| Register key can fail if clicked during its swing | The [developer’s itch.io reply](https://itch.io/t/5212736/remembering-this-game) says rapid clicks on the register keychain can leave the register stuck; wait for the swing to finish before clicking. The [GameFAQs walkthrough](https://gamefaqs.gamespot.com/pc/696505-cart-life-2013/faqs/68657) independently describes a “failed” response when opening the register too quickly. The corresponding code is grouped under `cartlife/GlobalScript.asc:14290` (“KEY-JANGLING BUG”). Animation timing / input-state gating is a useful diagnostic lead, but not a proven cause. | Developer-confirmed behavior; workaround only, no fix claim. |
| PB+J order dialogue overflows and cream-cheese order maps oddly | The walkthrough reports overflowing PB+J order text, sometimes blank choices, with “A bagel with” as the choice that proceeds; it says the cream-cheese customer response is “plain bagel.” The related preparation / sale handlers are in `cartlife/GlobalScript.asc` around `9654–9663` and `12078–12318`; inspect dialogue option construction and item identity/dispatch. | Player-reported; current behavior unknown. |
| Register change inventory can disappear after five notes or coins | The walkthrough says the fifth note or coin handed out makes that denomination visually disappear; if the transaction times out then, the player reports it is gone for later transactions. This points diagnosis toward register slot counts, denomination display updates, and timeout cleanup in `cartlife/GlobalScript.asc` around `14300–14590`, which maintains `changebillslot`, `changeslot`, and `changeclimbing`. It may overlap the existing missing-change reports. | Player-reported; not independently verified. |
| Melanie’s Saturday school routine may leave pickup state inconsistent | The walkthrough reports that after walking her daughter to school Saturday, whether her father picks her up that evening is inconsistent. School travel / schedule handling appears in `cartlife/GlobalScript.asc` around `11190` and `12361–12660`; compare weekday guards and state resets around the Saturday branch. | Player-reported; current behavior unknown. |
| Additional possible crash: `too_many_active_buttons` | The walkthrough records this error without reproduction steps. Capture the full AGS error, room, active GUI, and preceding interaction if it occurs; the report alone does not localize it. | Unverified historical report. |
| Product / content confusion: hot dogs, blueberries, nutmeg | The developer advises avoiding hot dogs (except Logan’s) and says not to look for blueberries or nutmeg. These may be known broken items or unavailable content rather than a general system defect; item availability, vendor stock, and character-specific recipes would need to be checked before classifying them. | Developer guidance; scope/cause unspecified. |
| Smaller UI / state anomalies in the walkthrough | The guide also notes a grayed-out sale button that sometimes still works, occasional full-size walking characters, and a possible Vinny unlock after finishing Melanie. These are anecdotal and may be build-specific. | Unverified reports. |

### Interpretation for future diagnosis

The strongest new evidence is about register interaction timing: both the developer and a separate guide describe a too-fast key click, and this repository labels a nearby source section for that bug. The disappearance report is also more specific than “no change”: it ties the symptom to handing out a fifth unit of one denomination followed by a transaction timeout. Treat both as reproduction leads, not proof of a current defect. Search results and guide notes can mix bugs with deliberate difficulty, missing content, or version differences; record the game build and exact reproduction before changing status.

### B1a preparation quiz fix validation

- Reproduction: set the menu to Plain Bagel, Coffee, Milk and Hot Dog, accept a cream-cheese bagel order, then select the first preparation step. The original build aborts with `ListBox.Items: invalid index specified`. The quiz should show the accepted order once among four answers and advance when its letter is entered.
- Change: the quiz scans valid menu entries, skips the accepted order, and supplies fallback choices when fewer than three candidates are available. Empty menus cancel through the shared sale cleanup. The quiz displays the long peanut butter and jelly order as “PB+J Bagel”.
- Validation: the full project compiled in AGS 3.6.3.17 with existing event linkage warnings. An isolated Windows engine probe invoked the preparation and confirmation handlers for menu sizes 0–5 and 14 with plain, cream-cheese, and PB+J orders. Empty menus cleared the active sale. Every nonempty case produced nonblank choices and advanced to assembly with the correct answer in all four positions. The probe reached its completion marker.
- Follow-up validation: AGS saved and restored a four-item cream-cheese order before preparation. The restored order opened the quiz and accepted the correct answer. Measuring PB+J answer text in the engine exposed that the B/D label was too short for two lines. Matching its height to the A/C label resolved the failure. The save/restore and label-fit probe reached its completion marker.
- Fixed and verified in AGS 3.6.3.17 from seeded orders. The engine identified the preparation button at the click coordinates. Dispatching its linked click event and entering the answer with simulated keyboard input advanced the four-item cream-cheese order and a subsequent seeded PB+J order to assembly. Rendered screenshots showed PB+J fitting in both answer columns. The final project compiled again with the probe removed. The cases seed accepted orders and exercise quiz input and preparation, rather than playing from character selection through payment.
- Normal playtest: as Vinny, with Pipeline Rinse, Pipeline Crest, Plain Bagel and Milk on the menu, a customer accepted homemade cream cheese. Preparation opened the quiz, and A advanced to assembly and a completed sale. The full cream-cheese answer wrapped into C and pushed Milk below the grid. The quiz now displays “Cream Cheese” in place of the full answer. The project compiled in AGS 3.6.3.17 with existing event linkage warnings. In a seeded AGS run using the same four menu entries, the shortened label fit on one row in both columns. Engine text-height checks passed and screenshots confirmed all four shown answers stayed in their rows.

### Q1 customer queue overflow and departure handling

- Reproduction on `777ec63`, game version `0.0.0.1`, AGS 3.6.3.17. Start Andrus at his open Franklin stand with ten queued customers, then have George approach as a priority customer. The original build tries to write queue index 10 and aborts. The expected result is that George keeps walking when the queue is full and can join when a slot opens.
- Change. The queue admits each customer once and applies its ten-slot limit to everyone. A departure removes only that customer, keeps the other customers in order, and clears the vacated slot. Closing the stand makes each queued customer walk away before the next opening.
- Validation. The full project compiled with the existing event-linkage warnings. An isolated Windows AGS run with seeded Franklin queues checked one, three, and ten customers, a priority arrival at capacity and after a slot opened, a priority arrival above the reputation limit, a duplicate approach with space available, and departures from the head, middle, and tail. An unrelated passerby preserved the line and its active sale. Empty-menu cancellation, price rejection, and patience timeout advanced the line once. The next customer reached the normal greeting. Exercising the cart-close handler released all three waiting customers, and closing an empty stand also completed.
- Save recovery. A save created with the original scripts included a hole, a duplicate, an invalid character ID, a customer in another room, and a stale entry past the recorded count. The fixed build restored the save and kept the valid customers within the recorded count in order, with the remaining slots empty.
- Fixed and verified from seeded AGS states. A full playthrough from character selection to a naturally full queue remains untested. Vinny's separate report of silent customers still needs a reproduction that identifies whether they join the queue.

### Superstore buttermilk price has no matching stock

- Report: while shopping as Vinny, buttermilk was missing at the Superstore. To verify, open its Ingredients tab and scroll through the stock.
- Source evidence: room 21 displays Jenny's ingredient inventory. Startup adds milk and cream to it but does not add buttermilk. The buttermilk purchase handler nevertheless defines a $4.88 price for room 21. Bigby and Organique explicitly stock buttermilk.
- Change (2026-12-04): room 21 now adds buttermilk to Jenny's stock if it is missing on entry, making the existing $4.88 purchase path available. The guard applies to existing saves as well as new games and avoids adding duplicate stock tokens. This restores availability using the already-defined store price.
- Validation: the complete uninstrumented project compiled in AGS 3.6.3.17 with existing event-handler linkage warnings. An isolated diagnostic copy entered room 21 with the original missing stock, checked that Jenny had one buttermilk stock item, called the existing look and purchase handlers, and asserted a $4.88 price, ten units granted, the player's buttermilk inventory item, and a balance of $15.12 from $20.00. The Windows engine reached the explicit `BUTTERMILK PROBE PASS` marker. Diagnostic edits were confined to the copy. Normal shopping GUI input, reentry, and loading a real older save remain playthrough checks.
- **Fixed** for stock availability and the purchase-handler flow in the seeded engine scenario.

### Vinny's map points to Franklin while his cart is in Alice's shop

- Reproduction: start a fresh Vinny run, talk to Alice at Georgetown Machinery until “Got Pushcart!” appears, and leave the cart inside. Open the map. The player confirmed the cart was sitting in the shop while the “Stand is here” marker pointed to 5th and Franklin.
- Expected: show the cart at the Collins District map point, which serves Georgetown Machinery.
- Cause: Alice's handoff parks the cart in room 12. The map had no marker position for that room and could show the marker at its previous or default position.
- Change: the map uses the Collins District point for the shop and sets marker visibility and position together. It hides the marker when there is no cart, the player is pushing it, the cart is in the room the player just left, or the map has no point for the cart's room.
- Validation: game version `0.0.0.1` compiled in AGS `3.6.3.17` with existing event-linkage warnings. An isolated game run started before the handoff, ran Alice's dialogue, and opened the map through the Collins street exit. Revision `326a7dd` showed Franklin and the fixed build showed Collins. Additional map visits checked the hidden marker before acquisition, after moving a cart from Franklin to an unmapped room, while pushing, and while leaving the cart in the room the player just left. The marker correctly reappeared at Franklin, Downtown, and Vinny's home when the cart was parked there.
- **Fixed** in the tested AGS scenario. Screenshots confirmed that “Stand is here” moved from Franklin to Collins. Loading a save made on the map immediately after the handoff in the original build also refreshed the marker to Collins in the fixed build.
- Earlier report: Alice opened the regular sales menu on a prior run with the same Franklin marker. That run may have resumed existing progress with the cart already in the shop. A skipped handoff has not been independently reproduced.

### Some NPCs stop at Vinny's cart without starting an order

- Player report: during the B1a playtest, occasional NPCs walked up to Vinny's open cart and stopped without opening a dialogue window. Later customers could still buy items. The silent visitors walked away when Vinny picked up the stand.
- Status: reported. Record the NPC, location, time, and whether waiting or initiating conversation starts an order. Check whether the NPC actually joins the queue and reaches the front before linking this to the known queue defects.

### R1/R2 register input and change slots

- **Reproduction.** On the original scripts, click the key again while the drawer is opening. The second click can fail the order before the customer’s cash is ready. With the drawer open, lay out three $1 bills, remove the middle one, then add $5. The game overwrites the third bill and displays a $7 total against $6 in visible cash. Fill the bill slots and let patience expire. The next customer’s payment can inherit occupied slots and hide the drawer denominations.
- **Change.** The key and drawer wait for their animations before accepting input and share one checkout check. Bills and coins fill the first empty slot, and each denomination becomes available again as soon as a slot opens. Sale initialization and exit use the same reset to clear slots, amounts, animations, and the upgraded change display. Running out of stock after a preparation mistake also stops the patience countdown. Logan uses the default drawer sprite so its checkout area is visible and clickable.
- **Validation.** Game version `0.0.0.1` compiled and started in AGS `3.6.3.17` with the existing event-linkage warnings. Seeded engine runs covered rapid clicks during register entry, drawer opening, and the customer cash slide, simulated held input across both release gates, and opening with the key cursor. They also covered middle and last slot reuse, five bills and nine coins at capacity, mixed denominations, exact-tender coins, ignored clicks on empty slots, successful checkout, and cleanup after timeout, exhausted stock, closing the stand, and leaving the room. Andrus, Melanie, Vinny, and Logan each finished two consecutive seeded orders, first through the lock and then through the drawer. The Georgetonian shortcut, ordinary assembly, and barista serving each started a working payment.
- **Save recovery.** An active register restored in the fixed build and completed checkout once. Saves created with the original scripts also loaded. An old save with the register open released the interrupted order, and an old idle save with stale slots started the next transaction with clean slots.
- **Fixed** in the seeded AGS scenarios. The checklist below tracks normal play from character selection.

### R3/R4 customer tender and register upgrade

- **Reproduction.** On the previous register code, a $6.25 sale could receive a $5 payment. If the same sale rounded up to $7, the register still drew only $5. Removing all visible money left $2 in the working total when it should have reached zero.
- **Change.** Assembly, barista serving, and the Georgetonian shortcut share the same payment setup. The register picks cash that covers the sale, fits the available slots, and leaves change the player can make. The cash on screen and the checkout comparison use the same whole-cent amounts. Free orders skip the drawer. A wrong amount shows a warning and leaves the cash in place so the player can adjust it and resubmit.
- **R3 validation.** Game version `0.0.0.1` compiled and ran in Windows AGS `3.6.3.17` with the existing event-linkage warnings. A seeded $6.25 coffee sale displayed $7 in bills. Removing the bills left zero, and returning $0.75 completed the sale and credited $6.25 once. An engine probe checked all six payment choices at 89 prices against the rendered denominations and available slots. Seeded runs exercised all four vendors, including a paid Georgetonian that timed out, a free paper that skipped the drawer, a barista sale, and a one-cent order completed through the drawer control. Consecutive Logan sales credited a 25-cent keep-the-change tip and a separate $5 tip once each.
- **R4 validation.** In a seeded Vinny visit to Alice, the register offer required a battery. The $50 battery purchase and $30 register installation were applied, and a balance of $29.99 was rejected for the latter. Loading the purchase save restored both upgrades and the balance. In the $6.25 sale the open drawer showed “Correct Change $0.75”, and an active save restored the hint and cash. The hint stayed visible after a wrong amount and cleared on timeout. The same seeded sale completed once after returning an excess bill and coin through their right-click button events. Alice's upgrade displays the answer, and the player still returns change through the drawer.
- **Older save recovery.** A save made on the previous revision with the mismatched $7 payment loaded, released the interrupted order, and kept the installed upgrade and wallet balance. The following sale completed with fresh cash.
- **R3 fixed and R4 display verified** in seeded AGS scenarios. The checklist below tracks normal play from character selection.

### F1 bun exhaustion while eating (2026-12-04)

- **Reproduction.** With one bun and its inventory item, eat it and invoke the eating action again. The original handler leaves the item after the first use and then reduces stock to -1 while increasing the eaten count again.
- **Change.** Bun eating requires positive stock. Exhaustion removes all bun inventory tokens and clamps nonpositive stock to zero, including stale stock from older saves when used. Eating a whole hot dog also requires positive bun and hot-dog stock and clears the bun item after using the last bun. Concise script comments explain the guards and cleanup.
- **Validation.** The full project compiled in AGS 3.6.3.17 with existing event-handler linkage warnings. An isolated Windows engine probe invoked the eating handler with one bun, retried at zero, used a stale item at -1, replenished to 16 buns, and ate a whole hot dog with one bun. Assertions checked quantities, inventory tokens, eaten counters, and unchanged nutrition on retry. All passed and the engine reached the explicit `BUN PROBE PASS` marker. The uninstrumented project compiled successfully before the diagnostic probe was added to its isolated copy.
- **Fixed** for eating in the seeded scenarios. Restocking was seeded rather than purchased, and older-save values were seeded rather than loaded from a save. Normal inventory input and save/load remain on the checklist. The separate F1 finding that successful hot-dog sales omit bun consumption remains open; this change does not close it.

## Full playthrough checklist

Add a checkbox here whenever a fix has a remaining check for a natural playthrough. Check a box once you see the expected behavior in normal play. Leave it open if the situation never comes up. For a failure, note the character, day and time, location, and what happened. Keep a save from just before the failure if available.

### All vendors

- [ ] **R1/R2 — Open the register and finish consecutive sales.** During a paid order, click rapidly or hold the button while the key, drawer, and customer cash animate. Once the drawer is ready, make change and finish the sale. Use the lock to finish one order and the drawer to finish the next. Include a Georgetonian sale, a drink served through the barista controls, and a hot dog sale as Logan. Press F2 at character selection to start Logan’s route.
- [ ] **R2 — Reuse change slots and recover from timeout.** Fill the bill and coin rows, remove a middle bill and coin, and refill both gaps. Confirm the total matches the displayed cash. Let the customer time out with the slots full, then serve the next customer and check that the drawer denominations work again.
- [ ] **R3 — Match the payment and make change.** Try an exact or rounded payment on a cent-priced item. Count the displayed cash, remove it to reach zero, and lay out the correct change. As Melanie, try a higher-priced coffee such as $6.25 if a customer accepts it. Submit too much change. Check that the warning leaves the drawer open with the same cash, then right-click the excess and resubmit. Complete the sale and check the income list for one sale entry. Include a paid Georgetonian and a drink served through the barista controls. Try a free item and confirm it skips the drawer.

### Andrus

- [ ] **F1 — Exhaust buns by eating.** Buy buns, eat down to the last one, save and reload, then eat it. The bun item should disappear. Further eating must not grant nutrition or drive stock below zero. Buy another box and confirm eating works again. Also eat a whole hot dog with one bun and confirm the bun item disappears.

- [ ] **N1 — Complete the cat search after visiting the motel office.** On day two, enter and leave the office before Su Chin comes out and confirm she still makes her timed entrance. After she appears, visit the office again and confirm she is still visible and can be spoken to. Save and reload after returning, talk to Su Chin, then make another office visit while she follows Andrus. Find Mr. Glembovski and confirm Andrus can leave by the street exit.
- [ ] **Q1 — Full queue at Franklin.** If ten customers are waiting and George approaches, he should keep walking without a crash. If he approaches again after a slot opens, he should be able to join.
- [ ] **Q1 — Closing with a line.** Close the stand while several customers are still waiting. Everyone should walk away. Reopen and check that the next customer can order.

### Melanie

- [ ] **N2 — Preserve Laura's absence after Seth's pickup.** Play through Saturday pickup, then at home during the 7 a.m. hour open and close the inventory menu several times. Laura should remain with Seth. Save and reload, repeat the menu check, then leave and reenter the house and confirm she stays absent. Record the time and keep a save if pickup itself fails.
- [ ] **N2 — Normal school morning.** On a weekday while Melanie retains custody, open and close the menu at home during the 7 a.m. hour. Laura should still be placed at the door. Speak to her and complete the normal trip to school, checking that the dialogue and travel remain available.

### Vinny

- [ ] **Superstore buttermilk.** Open the Ingredients tab and scroll to buttermilk. Buy a carton for $4.88 and confirm ten units are added and the wallet is charged once. Leave and return and check that the stock entry appears once. Load an older save with missing Superstore buttermilk, enter the store, and repeat the shopping check.

- [ ] **B1a — Cream cheese quiz.** With exactly four entries on the menu, accept a cream cheese order and start preparation. All four answers should fit in their rows. Pick “Cream Cheese” and finish the sale.
- [ ] **B1a — PB+J quiz.** If a PB+J order comes up, check that “PB+J Bagel” fits on one row and that picking it advances to assembly.
- [ ] **Cart map marker.** In a fresh Vinny run, open the map before getting the pushcart and check that no stand marker appears. Get the pushcart from Alice, leave it inside Georgetown Machinery, then open the map from the Collins District street and check that “Stand is here” points to Collins District. Move the cart to another mapped district, park it, and check that the marker follows it to the new location.
- [ ] **R4 — Buy and use Alice’s register upgrade.** Try the register with an unpowered cart, buy the $50 battery, and install the $30 register. Open the drawer for a sale and confirm the hint equals payment minus price. Return the cash manually. Check that the hint stays visible after a wrong answer, clears on timeout, and shows the amount due on the next order. Save and reload after installation, then verify the hint in another sale.

## Future UI improvements

- Add AM/PM indicators to the transit menu times so players can tell morning and evening departures apart.
- Consider adding Logan as the fourth vendor in the character-select carousel, with a question mark while locked. One earlier idea was to unlock him after Andrus's and Melanie's playthroughs and a qualifying Vinny checkpoint; the unlock structure remains undecided (see the Logan campaign epic below).

## Future development

### Logan campaign restoration

- **Status:** Deferred, post-stabilization expansion. Keep this work outside active bug-fixing sprints until the existing game, original campaigns, and save system are sufficiently stable.
- **Preservation and research:** Inventory and preserve surviving original AGS scripts, rooms, sprites, animations, dialogue, and other Logan assets before changing them. Record what is restored from original material separately from newly authored content, and investigate the surviving implementation before deciding what is missing.
- **Gameplay and integration:** Restore, complete, and test Logan's F2-accessible route, including hot dog supplies, preparation and sales, cart purchasing and upgrades, dialogue, dreams, his home, and character selection, save, load, and continue behavior. Test normal play and campaign outcomes alongside the existing vendors.
- **Story and progression:** Develop his campaign around his former advertising career, caring for his sick father, and running his hot dog business. Create events, objectives, consequences, and endings that balance these responsibilities and fit Hofmeier's grounded, understated tone. Distinguish documented original ideas from new interpretations; do not assume the surviving campaign is complete.
- **Character unlocks:** One proposed future structure would unlock Vinny by completing Logan's story. This is an open proposal, not a decision; reconcile it with the earlier Logan unlock idea above before implementation. Consider an optional classic compatibility mode that retains the original character-selection behavior.
- **References:** Hofmeier's [2013 interview](https://brindlebrothers.blogspot.com/2013/03/pulling-off-psychic-kiss-conversation.html) describes Logan's cut backstory. The original source includes the [F2 selection shortcut](https://github.com/gondur/cartlife_src/blob/master/cartlife/room1.asc) and [global scripts](https://github.com/gondur/cartlife_src/blob/master/cartlife/GlobalScript.asc); inventory and verify the actual project assets during research.
