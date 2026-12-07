# Known Bugs and Fix Status

This ledger collects historical player reports and tracks their status against this checkout. Historical reports remain unverified unless a reproduction and validation are recorded here. The [controlled gameplay diagnoses](#controlled-gameplay-diagnoses-2026-12-03) record the exact conditions reproduced for Su Chin and Laura; later sections record fixes and remaining natural-play checks.

## Bug status summary

**Unresolved** means no fix has been made; diagnosis or documentation alone does not change this status. **Needs review** means a fix is in the repository, but a full manual playthrough check is still pending. **Verified** means the fix has passed that manual playthrough check. Seeded engine probes and compilation are recorded below, but do not by themselves complete the manual review.

| Bug | Status | Notes |
| --- | --- | --- |
| Baseline AGS compilation blockers (`SetGlobalInt`, malformed string, startup brace) | Verified | The full project compiles and starts in AGS 3.6.3.17. |
| Character selection shows idle artwork over the selected portrait and ignores Enter | Verified | The full card and Enter-to-start flow work with a copy of the affected progress file. |
| B1a preparation quiz crash with four menu entries | Needs review | Fixed and seeded preparation tests passed; natural customer-driven flow remains pending. |
| B1b cream cheese order identity, price, and stock | Needs review | Fixed in seeded engine checks. Normal shopping and checkout remain to be checked. |
| Q1 customer queue overflow and departure handling | Needs review | Fix is in the repository; natural arrival of the full-queue state remains unchecked. |
| Vinny's cart map marker points to Franklin | Needs review | Fix is in the repository; manual playthrough review is not recorded. |
| Some NPCs stop at Vinny's cart without starting an order | Needs review | Fix is in the repository; manual playthrough review is not recorded. |
| Superstore buttermilk stock does not match its price | Needs review | Fix is in the repository; manual playthrough review is not recorded. |
| R1/R2 register key-jangling, change slot overwrite, and timeout carryover | Needs review | The reproduced rapid-click failure and cash handling defects passed seeded checks. Natural register use and save/reload checks remain pending. |
| R3/R4 register tender/change display and upgrade behavior | Needs review | Fix is in the repository; natural Alice upgrade and transaction flow remains pending. |
| N1 Su Chin disappears during the cat search | Needs review | Fixed in seeded engine scenarios; natural cat-search playthrough remains pending. |
| N2 Laura returns home during weekend absence after menu close | Needs review | Fixed in seeded engine scenarios; natural pickup, save/load, and school travel checks remain pending. |
| F1 eating exhausted hot-dog buns | Needs review | Fixed in seeded engine checks; purchase and loaded-save inventory flow remains pending. |
| F1 hot-dog sales do not consume buns | Needs review | Fixed in seeded checkout scenarios; natural checkout, restocking, and save/load checks remain pending. |
| H1 hot-dog refusal and plain-fallback queue handling | Needs review | Fixed in seeded scenarios; normal negotiation and completed checkout remain pending. |
| Melanie Americano preparation after an officer leaves | Needs review | Fixed in seeded engine scenarios; normal customer flow remains pending. |
| H1 one-cent topping quotes and Everything Dog pricing | Needs review | Fixed in seeded AGS scenarios. Normal play through the price menu and register remains pending. |
| Georgetonian papers, other reported missing change, and denomination workaround | Unresolved | Historical reports or workaround only; no verified fix for these symptoms is recorded. |
| Separate Mr. Dombrovski interaction report | Unresolved | Historical report remains unverified and has no recorded fix. |
| Kyam ignores the second item on a two-item menu | Needs review | Fixed in seeded repeat-order checks. Natural ordering and checkout remain pending. |
| “Fatality” source comment issue | Unresolved | Source comment says it seemed fixed historically, but current behavior is unverified and no fix is established in this ledger. |
| G1 Basilica character-not-in-room report | Needs review | Reproduced and fixed the late breakfast wake crash in AGS. The exact historical route and normal play remain unverified. |
| Bramford's Ask About → Permits dialogue | Needs review | Fixed the automatic refusal with an empty permit inventory and the misleading Collins price. Seeded AGS checks passed. |
| Historical report of a broken tutorial after speaking to a passerby | Unresolved | The speaker mix-up was reproduced and fixed under T1. The report does not specify where progress stopped. |
| Movement stuck at screen boundary | Needs review | Fixed a reproduced right edge lock on the travel walkway. The historical report does not identify a room or route. |
| Cream-cheese preparation instructions / unavailable bagel ingredients | Unresolved | Historical reports with unclear cause; no fix is recorded. |
| Occasional scripting error / unspecified second-day game-ending behavior | Unresolved | Reports lack actionable reproduction details; no fix is recorded. |
| Register negative balance, failed opening, blocked transaction, and cash/save corruption reports | Unresolved | Historical reports beyond the specific R1–R4 reproduced fixes remain unresolved or unverified. |
| Register-related crash serving three customers; inconsistent daughter state | Unresolved | Historical reports; no fix is recorded for these specific symptoms. |
| C1 register animation cleanup / `too_many_active_buttons` reports | Unresolved | Cleanup behavior was investigated, but historical crash was not reproduced or confirmed fixed. |
| C1 “The Three” crash report | Unresolved | Seeded milk-order checks passed, but the historical crash remains unresolved. |
| M1 character scaling anomaly | Unresolved | Giant appearance was not reproduced; no fix is recorded. |
| T1 Andrus tutorial uses the last passerby's speaker | Needs review | Timothy now delivers the reminder and price feedback after a street conversation. Seeded AGS checks passed. |
| U2 gray sale button still active | Needs review | Sale option state now controls button input and the click handler checks the option; AGS 3.6.3.17 compiles successfully, while normal UI verification remains pending. |
| U3 menu selection and price panel beyond 14 entries | Needs review | All 18 entries were reachable in seeded AGS checks. Acquisition and customer checkout through normal play remain pending. |
| N2b Saturday school and Seth's weekend pickup | Needs review | The Saturday handoff and school guards passed seeded engine checks. A natural Friday-to-weekend playthrough remains pending. |
| Product/content reports (hot dogs, blueberries, nutmeg) | Unresolved | Scope and cause remain unclear; no fix is recorded. |
| Vinny unlock and other smaller UI/state anomalies | Unresolved | Historical anecdotal findings; no fixes are recorded. |

## Reports from GitHub Issue 2

Issue: [Combined bugs collected on Steam](https://github.com/gondur/cartlife_src/issues/2) (still open when reviewed). The issue links the reports below. Its commenter asks for individual, detailed bug reports; no fix is recorded there.

| Bug / report | Report details | Status |
| --- | --- | --- |
| Cream Cheese cannot be added | [Steam discussion](https://steamcommunity.com/app/233390/discussions/0/630800447122568723/): As Vinny, a player had purchased cream cheese and carried it during sales. Accepting a customer’s request still charged for a plain bagel, and the player could not apply the cheese. A reply calls this a bug and says it would not be fixed. | Reproduced and fixed in seeded engine checks. See [B1b](#b1b-cream-cheese-order-fix-validation). |
| Upgraded register does not make change automatically | [Steam discussion](https://steamcommunity.com/app/233390/discussions/0/846960628352578130/): A player says the upgraded register still required manual change-making, including in a new game. Replies also report too little cash in the drawer, a five-bill limit per transaction, and bills unavailable on the next transaction after timing out. | Alice promises a change display, and the player hands back the cash. The display and purchase were verified under [R4](#r3r4-customer-tender-and-register-upgrade). The reproduced cash and timeout defects are covered by [R1/R2](#r1r2-register-input-and-change-slots) and [R3](#r3r4-customer-tender-and-register-upgrade). |
| Missing change / Georgetonian papers | [Steam discussion](https://steamcommunity.com/app/233390/discussions/0/630800445757699911/): The original post broadly lists register upgrade, change, and Georgetonian problems without reproducing steps. | Reported; specific cause and fix status unclear. |
| Change vanishes from register | [Steam discussion](https://steamcommunity.com/app/233390/discussions/0/846963165547891649/): A player says drawer change disappears while making change for a customer. A reply reports that switching denominations worked and speculates the game rejects inefficient combinations. | The reproduced slot overwrite and timeout carryover are fixed under [R1/R2](#r1r2-register-input-and-change-slots). The reported denomination workaround remains unverified. |
| Character disappears; interaction unavailable | [Steam comment](https://steamcommunity.com/app/233390/discussions/0/630800445757699911/#c540733523835423941): A player says Su Chin disappears after Andrus enters and exits the motel office on day two, preventing progress. Another linked [comment](https://steamcommunity.com/app/233390/discussions/0/810923021692004699/#c810924134009413301) mentions being unable to talk to the woman outside while looking for Mr. Dombrovski. | The motel office sequence is **fixed** in the seeded [N1 test](#su-chin-disappears-during-the-cat-search-n1). The separate Mr. Dombrovski report remains unverified. |

A comment in the register thread suggests waiting for the register key’s dangling animation to finish. The reproduced rapid-click failure is covered by [R1](#r1r2-register-input-and-change-slots).

## Additional Source-Code Notes

These comments are leads for later review, not proof that a defect remains in the current build:

- The historical `gMake` comment referred to [hot-dog topping refusals](#h1-hot-dog-refusal-and-plain-fallback). The same symptom had a separate cause in [Melanie's Americano orders](#americano-preparation-after-an-officer-leaves).
- The old `Kyam.sellRandom()` comment gave no symptom. Testing the marked conversation identified [a repeat-order selection defect](#kyams-repeat-orders-on-a-two-item-menu).
- `cartlife/CustomFunctions.asc:9758` — describes a “fatality” bug as seeming fixed in an April 30 update, while retaining the note. This is the only explicit source comment suggesting a fix; it is not runtime-verified.
- The Basilica source note points to Rebecca's early morning route in `cartlife/room2.asc`. The existing guard passed a seeded check. A separate path through the same room could still trigger the reported error during [Rebecca's breakfast wake scene](#g1-rebeccas-breakfast-wake-crash).
- A debug comment in `cartlife/GlobalScript.asc` points to Bramford's Permits topic. See [Bramford's permit dialogue](#bramfords-permit-dialogue) for the behavior reproduced from that lead.

## Confirmed Project Fixes

The project history documents AGS 3.4 compilation and a 32-bit color change for modern display compatibility. These are project/build improvements, not confirmed fixes for the gameplay reports above. The original issue discussion leaves the gameplay reports open. Fixes verified in this checkout are listed below.

### Baseline room compilation: undefined `SetGlobalInt` (2026-12-03)

- Build: this checkout, project version `0.0.0.1`, AGS Editor `3.6.3.17`.
- Reproduction: compile an isolated copy of `cartlife/Game.agf` with `EnforceObjectBasedScript=True`. AGS fails to save `room1.crm` with `room1.asc(131): Undefined token 'SetGlobalInt'` and exits with code 1.
- Expected: the room compiles with the legacy global-integer functions used throughout the game available.
- Cause and change: object-based scripting enforcement hides the legacy API declarations. Set `EnforceObjectBasedScript=False` in `Game.agf`, restoring the existing engine functions and shared global-integer storage without changing room logic.
- Additional baseline blockers exposed by the first rebuild: `CustomFunctions.asc:9451` had a duplicated `"); blab1();` suffix causing an unterminated string, and `GlobalScript.asc:667` prematurely closed the Vinny startup branch, placing the later public-startup `if` outside `game_start`. Removed the duplicated suffix and the extra closing brace.
- Validation: an isolated copy of the updated project compiled successfully with AGS `3.6.3.17` (exit code 0); room 1 saved successfully. AGS still reports existing event-handler linkage warnings. See the character selection check below for startup validation.

### Character selection with invalid progress (2026-12-06)

- **Reproduction.** In an isolated AGS 3.6.3.17 build, use a copy of the affected `data.dat` with `-1` for Andrus, Melanie, and Vinny and `1` for the bonus flag. Let the opening animation finish and press Right. The portrait changes, but the idle artwork remains visible behind it. Pressing Enter leaves the game on the selection screen.
- **History.** The pre-PR #6 revision `fe35cec` shows the same mixed artwork and stays on the carousel after Enter with the affected data. With clean progress it renders Melanie’s full card and advances to her story menu. The carousel room, progress loader, and confirmation routine did not change between that revision and the reported build.
- **Fix.** The progress loader uses the unplayed state for missing or out-of-range character entries and preserves valid entries in the existing file format. The game applies progress changes in memory before writing the file.
- **Validation.** The full project compiled in AGS 3.6.3.17 with the existing event linkage warnings. From a normal launch with the affected progress copied into an isolated profile, Right opened Melanie’s full card and Enter advanced to her story menu. Startup wrote the repaired progress values `0, 0, 0, 1`. The pre-PR #6 build rewrote a file containing only Andrus’s valid entry as `1, -1, -1, 1`. The fixed build wrote `1, 0, 0, 1` and also handled an absent file and a mix of valid and invalid entries.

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
- **Remaining check.** The test seeded the post-pickup flag. Play through Seth's pickup and a normal weekday school morning, including the school dialogue. See [N2b](#n2b-saturday-school-and-seths-weekend-pickup) for the separate schedule fix.

### N2b Saturday school and Seth's weekend pickup

- **Reproduction.** In game version `0.0.0.1`, seed Melanie away from home at 8:30 a.m. on Saturday with custody and Laura at school. With the original scripts, Laura was still at school and the custody flag was still clear 80 updates later. Seth's Wednesday dialogue says that he will collect Laura on Saturday morning.
- **Cause.** The school routines accepted Saturday and the house only started Seth's pickup countdown on entry. Leaving the house prevented the scene from completing, and another entry restarted the countdown.
- **Change.** Laura's school routine runs Monday through Friday while Melanie has custody. Starting at 8 a.m. on Saturday, the existing pickup scene plays if Melanie is home. If she is out, the handoff happens offscreen. Both paths set the existing custody flag, so returning home or loading a save after the handoff does not repeat it.
- **Validation.** The full project compiled with AGS 3.6.3.17 and its existing event linkage warnings. Isolated Windows engine runs checked that Laura offers no Saturday walk to school, the pickup waits until 8 a.m. even after a room change, the house scene completes, and the handoff also happens while Melanie is away. Laura stayed away after house entry and save/reload. A Tuesday control still placed Laura outside school at pickup time.
- **Status.** Fixed in the seeded scenarios. Normal play from the Friday checkpoint remains on the checklist.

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
| H1 hot-dog refusal | Originally, sauerkraut refusal and plain fallback both removed the buyer and opened preparation. Fixed and verified in the [H1 validation](#h1-hot-dog-refusal-and-plain-fallback) below. |
| Q1 full queue crash | With `queposition=10`, George's priority property admitted him beyond a ten-entry queue and crashed at `GlobalScript.asc:2966`, index 10 outside 0–9. A three-entry control admitted him safely. Natural arrival of that exact full state still requires a normal-game regression. |
| U2 gray sale button | With sale option 3 off, button sprite was 6779, Enabled/Clickable remained true, and its handler reached `Genericbuy`. The fix now disables both input properties when the option is off and guards the click handler. |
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
| Tutorial can be broken by speaking to a passerby | [Unofficial bugs list](https://steamcommunity.com/app/233390/discussions/0/810919057069154448/): A player says that, during the tutorial prompt to open the menu, speaking with a random person first can break the tutorial. The excerpt calls a second issue game-breaking but does not identify it. | [T1](#t1-andrus-tutorial-speaker-after-a-passerby-conversation) covers the reproduced speaker mix-up. A progression block remains unverified. |
| Movement becomes stuck at a screen boundary | [So many bugs!](https://steamcommunity.com/app/233390/discussions/0/846955554656150061/): A player reports that in some areas, walking too far right prevents walking left again. The same excerpt mentions a “specials bug” without details. | The right edge symptom was reproduced and fixed on the [travel walkway](#travel-walkway-screen-boundary). The original route is unknown. |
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
| Register key can fail if clicked during its swing | The [developer’s itch.io reply](https://itch.io/t/5212736/remembering-this-game) describes rapid clicks on the register keychain leaving the register stuck. The [GameFAQs walkthrough](https://gamefaqs.gamespot.com/pc/696505-cart-life-2013/faqs/68657) describes a failed sale when opening the register too quickly. | The reproduced rapid-click failure is covered by [R1](#r1r2-register-input-and-change-slots). |
| PB+J order dialogue overflows and cream-cheese order maps oddly | The walkthrough reports overflowing PB+J order text, sometimes blank choices, with “A bagel with” as the choice that proceeds; it says the cream-cheese customer response is “plain bagel.” The related preparation / sale handlers are in `cartlife/GlobalScript.asc` around `9654–9663` and `12078–12318`; inspect dialogue option construction and item identity/dispatch. | Player-reported; current behavior unknown. |
| Register change inventory can disappear after five notes or coins | The walkthrough says the fifth note or coin handed out makes that denomination visually disappear; if the transaction times out then, the player reports it is gone for later transactions. This points diagnosis toward register slot counts, denomination display updates, and timeout cleanup in `cartlife/GlobalScript.asc` around `14300–14590`, which maintains `changebillslot`, `changeslot`, and `changeclimbing`. It may overlap the existing missing-change reports. | Player-reported; not independently verified. |
| Melanie’s Saturday school routine may leave pickup state inconsistent | The walkthrough reports an inconsistent pickup after walking Laura to school on Saturday. | The Saturday school and handoff paths were fixed and checked in [N2b](#n2b-saturday-school-and-seths-weekend-pickup). |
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
- **Key-jangling recheck.** The lock click handler now explicitly submits change only when cash is ready, alongside the existing animation and mouse-release guards. The full project compiled in AGS 3.6.3.17 with existing event-linkage warnings. A Windows engine probe fired the linked lock event repeatedly during the initial swing, drawer opening, and cash slide. On two consecutive seeded newspaper sales it verified that early clicks neither failed nor completed the order, a fresh click opened the drawer, and removing the tender and submitting change credited each sale once.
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
- **Fixed** for eating in the seeded scenarios. Restocking was seeded rather than purchased, and older-save values were seeded rather than loaded from a save. Normal inventory input and save/load remain on the checklist. Bun consumption during sales is covered by the following F1 sale fix.

### F1 bun consumption during hot-dog sales (2026-12-05)

- **Reproduction.** In game version `0.0.0.1`, seed three buns and ten hot dogs, then complete a plain hot-dog checkout. The original checkout leaves three buns while reducing hot dogs to nine. The same omission exists in all seven plain and topped sale branches.
- **Change.** Every successful hot-dog checkout consumes one bun through a shared helper. The existing exhaustion cleanup removes all bun inventory tokens after the last bun; it remains shared with eating. A concise comment explains why all variants use the helper.
- **Validation.** The complete uninstrumented project compiled in AGS 3.6.3.17 with exit code 0 and existing event-handler linkage warnings. An isolated diagnostic build ran the real checkout in the Windows 3.6.3.17 engine for Hot Dog, Red Dog, Yellow Dog, Orange Dog, Chili Dog, Kraut Dog, and Everything Dog, each with three buns and with one bun (14 cases). Assertions checked one bun and one hot dog consumed, one sale recorded, $2 revenue, retained tokens while stock remained, and removal of duplicate tokens on exhaustion. All passed with `F1 PROBE PASS: 14 checkout cases`. Removing the new consumption calls made the identical probe fail on the first checkout: `buns 3 expected 2`. The probe used normal startup, seeded orders and inventory, bypassed sale popup presentation, and suppressed tips and customer departure; diagnostic edits stayed outside the editable project.
- **Fixed** for bun consumption in the seeded checkout scenarios. Normal customer input, restocking, save/load, and the next order after exhaustion remain on the full playthrough checklist.

### H1 hot-dog refusal and plain fallback

- **Reproduction.** A sauerkraut customer refuses a $40 surcharge on a normally priced hot dog. The refusal removes the buyer but falls through to `Make`. Choosing a plain dog instead also removes the buyer before preparation. The same refusal fallthrough exists in the ketchup/mustard, chili, and everything branches.
- **Change.** Each of the nine refusal paths returns after its existing departure cleanup. Sauerkraut's accepted plain fallback keeps the buyer queued. Comments explain why refusals must stop and accepted fallbacks must retain the customer.
- **Validation (2026-12-04).** The complete uninstrumented project compiled in AGS 3.6.3.17 with exit code 0 and existing event-linkage warnings. An isolated diagnostic copy ran 18 seeded cases in the Windows 3.6.3.17 engine: expensive and unavailable ketchup/mustard, chili, everything, and sauerkraut choices, including single-condiment alternatives. Assertions checked calls into the real `Make`, queue length and front customer, plain order identity and $1 base price, and unchanged hot-dog/bun stock during negotiation. All cases passed with the explicit `H1 PROBE PASS` marker. The harness forced the random fallback choice and skipped dialogue presentation; departure and preparation handlers remained active. Diagnostic changes stayed outside the editable project. A subsequent diagnostic rebuild reported a locked SDL2 DLL while copying Windows output; the uninstrumented build had already succeeded, and the updated diagnostic data completed the engine assertions.
- **Fixed** for refusal fallthrough and premature departure during plain fallback in the seeded engine scenarios. Completing checkout and seeing the following customer's greeting through normal input remain natural-play checks. The [pricing fix](#h1-one-cent-topping-quotes-and-everything-dog-pricing) covers one-cent quotes and Everything Dog totals. Bun consumption during sales is covered by the F1 sale fix above.

### H1 one-cent topping quotes and Everything Dog pricing

- **Reproduction.** Logan’s topping sliders treated one cent as free when stock was available. A one-cent price that reached negotiation matched neither of its price checks. With a $1 base and $0.25 each for chili and jalapenos, the Everything Dog dialogue quoted $1.50, but the customer’s limit and register used $2.50. The sauerkraut dialogue could also accept the topping without adding it to the sale.
- **Change.** One cent is a paid surcharge and zero is free. Everything Dog uses the same whole-cent total for the quote, the customer’s price limit, and checkout. The total includes the base price once and charges for sauerkraut only when accepted. A completed sale deducts that portion from stock.
- **Validation.** AGS 3.6.3.17 compiled the project with existing event linkage warnings. An isolated engine run passed eight seeded scenarios covering one-cent ketchup and mustard combined, chili and sauerkraut orders, an Everything Dog with mixed free and paid toppings, accepted and declined sauerkraut, the plain fallback, all-free toppings, and a $1.50 order. The probe checked the pricing labels, dialogue text, preparation, register submission, revenue, and sauerkraut stock. It supplied the customer choices and correct change and skipped presentation waits.
- **Status.** The fix passed seeded engine verification. The normal-play check below remains open.

### Americano preparation after an officer leaves (2026-12-05)

- **Reproduction.** As Melanie, offer a $1 Americano and a $40 Pipeline Crest, with brewed Coffee absent from the menu. When Thales or Johns asks for coffee and agrees to the Americano, the bug appears if the script picks Pipeline Crest as the random item. The officer rejects the soda and leaves the queue, but Americano preparation opens. The accepted Americano should open preparation once with the officer still at the front of the queue.
- **Change.** Both officers now go directly to the agreed Americano in their regular and permit-check conversations. If the Americano itself is too expensive, the existing refusal ends the sale and leaves preparation closed.
- **Validation.** The complete uninstrumented project compiled in AGS 3.6.3.17 with existing event-linkage warnings. An isolated Windows engine probe ran both conversations for each officer with an accepted Americano, a refused Americano, and an accepted random fallback when Americano was absent (12 cases). It seeded the menu and queue, forced the random selection where applicable, and skipped dialogue waits. The baseline opened preparation with the buyer gone in all four accepted Americano cases. The fixed build passed all 12 checks for preparation, the countdown, buyer and queue state, and cup stock.
- **Fixed** in the seeded engine scenarios. The full playthrough checklist tracks the same orders through normal play.

### B1b cream cheese order fix validation

- **Reproduction.** As Vinny, offer a $1 plain bagel with $0.50 cream cheese and have Toney accept it with only purchased cheese in stock. The original order script opens preparation for a $1 plain bagel. The homemade branch named the topping but kept the plain price and could deduct cheese at both acceptance and checkout.
- **Change.** Every accepted cream cheese order uses the correct preparation answer and carries the agreed total into the register and accounting. Completed sales use one bagel and one portion of cheese, choosing homemade first when both are stocked. Availability uses actual portion counts, including when an empty container is still in inventory. Price displays and the income log format the agreed amount from whole cents.
- **Validation.** AGS 3.6.3.17 compiled the full project with existing event linkage warnings. An isolated Windows engine run seeded Toney and a four item menu, then called the order, quiz, assembly, and register handlers. The original order script failed the first case by opening preparation for a plain bagel. The fixed build passed 11 cases covering purchased and homemade stock, the last portion, free and paid toppings, expensive offers, plain fallback, cancellation at the register, and nonpositive legacy quantities. Assertions covered the quiz, displayed register price, payment, sale notification, income log, and inventory. The probe skipped dialogue waits and the conversation after checkout, and set the correct change directly before submitting it.
- **Fixed** in the seeded engine cases. Verify the shopping, register input, stock exhaustion, and save/load flow through normal play using the checklist below.

## U2 gray sale button fix

- **Change.** `BuyorTalk()` now enables the sale button only when option 3 is on; `tbSale_OnClick` also checks the option before starting sale dialogue.
- **Validation.** The full project compiled successfully in AGS 3.6.3.17 with existing event-linkage warnings. Normal UI checks remain pending.

## U3 menu selection and price panel (2026-12-05)

- **Reproduction.** In game version `0.0.0.1`, stock enough products for at least 15 menu entries. The original random customer selection never reaches the fifteenth entry and the price panel has no way to show entries beyond 14. An empty or shrinking menu can also leave the old selection outside the list.
- **Change.** Random orders use the full list of stocked items, and dispatch checks that the selected entry still exists. The price panel reuses its existing buttons to show a second page when more than 14 items are stocked. Specialty bagels appear on the menu without a price slider and are removed when their own batch runs out.
- **Validation.** The full project compiled in AGS 3.6.3.17 with existing event-linkage warnings. An isolated Windows engine run seeded stock, equipment, and the three entries normally added by shopping. The game's inventory update produced all 18 entries. In 1,000 draws the engine selected each entry, and dispatch sent the final specialty bagel to its order handler with the expected price. The probe invoked both page buttons and opened the price panel for an editable product in position 18. It also checked depletion, the return to one page at 14 items, and safe dispatch with zero or one item. All assertions passed. Normal acquisition and completed customer sales remain on the checklist.
- **Comparison and existing saves.** Restoring the original selection cap in the diagnostic build failed the 18-entry coverage check. A save created by a diagnostic build of the previous revision loaded in a diagnostic build of the fix and retained its wallet balance.

## T1 Andrus tutorial speaker after a passerby conversation

- **Reproduction.** In game version `0.0.0.1`, reach Andrus's first price menu prompt on Franklin Avenue. Speak to Bramford and end the conversation. Ask for the reminder at the stand, or open the menu, set the paper price to $1, and close it. In the original script Bramford delivers the reminder and appears as the Janitor during the price feedback. Timothy should deliver both.
- **Change.** The reminder and the pricing lesson each select Timothy before they use the shared dialogue code, which otherwise keeps the speaker from the last conversation.
- **Validation.** AGS 3.6.3.17 compiled the full project with existing event linkage warnings. Isolated Windows engine runs started at a seeded checkpoint, exercised Bramford's conversation and the menu handlers, and used slider-derived prices. The baseline used Bramford for both parts. The fixed build used Timothy with or without an interruption, offered a retry at $0.40 and $2.00, and awarded one Franklin permit and advanced the plot to stage 3 after accepting $1. The probe simulated input and shortened dialogue waits.
- **Status.** The speaker mix-up is fixed in the seeded scenarios. Normal play from character selection through the first sale remains on the checklist.

## Kyam's repeat orders on a two-item menu

- **Reproduction.** In game version `0.0.0.1`, serve Kyam once, then stock only Pipeline Crest and Pipeline Rinse. When he returns and asks for whatever is available, he always picks the first menu item. With three or more items, this conversation already picks randomly.
- **Change.** The open-ended conversation now picks from all stocked products and uses the same selection for the dialogue and preparation. A one-item menu still yields its only product.
- **Validation.** The complete project compiled in AGS 3.6.3.17 with existing event-linkage warnings. A Windows engine probe forced Kyam's open-ended repeat conversation and skipped dialogue waits. The original build picked only the first product across 24 orders on a two-item menu. The fixed build picked every stocked item across 72 orders on one-, two-, and three-item menus. Every quote matched the item and price sent to preparation, and Kyam stayed at the front of the queue. An empty menu sent Kyam away without starting preparation.
- **Status.** Verified in seeded engine scenarios. Normal customer arrival and payment remain on the checklist.

## G1 Rebecca's breakfast wake crash

- **Reproduction.** Seed Melanie before Monday's first school pickup (`melplot == 1`) and return home from the dream room at 8:15 a.m. Room entry places Rebecca in room 24 for the day, then resets the clock to 6:35 a.m. for the breakfast scene. The original breakfast route stops at its first waypoint with `MoveCharacterPath: character Rebecca is not in current room 2 (it is in room 24)`.
- **Change.** The breakfast setup now brings Rebecca into Melanie's house at her dialogue position and applies her usual house scaling. The separate early morning guard still handles its own route later in the room script.
- **Validation.** The full project compiled in AGS 3.6.3.17 with the existing event linkage warnings. The bundled Linux engine reproduced the original error and confirmed that the fixed build places Rebecca in room 2 and starts her route after queuing all four waypoints. The isolated check seeded the return from the dream and skipped presentation. A separate seeded 5:15 a.m. entry forced Rebecca offscreen before the existing early morning guard and confirmed that it restored her and started her route. Normal play remains on the checklist. The historical source note has no exact reproduction steps.

## Bramford's permit dialogue

- **Reproduction.** As Andrus, ask Bramford about Permits while holding none of the six permits in his offer dialogue. The original build starts that dialogue with only “Not right now” enabled. AGS automatically selects the sole option, so Andrus declines a sale without player input. The old Collins option also quotes $50 even though its response always declines the offer. The historical debug comment does not describe a specific symptom.
- **Change.** Refresh the offer options from the vendor's permit inventory each time. If there is no offer, return directly to the topic list as soon as Bramford finishes speaking. Label Collins as an offer without a price.
- **Validation.** AGS 3.6.3.17 reproduced the automatic refusal and compiled the full fixed project with the existing event linkage warnings. An isolated engine run started with seeded conversation and inventory state, skipped dialogue waits, and selected options through a diagnostic callback. All four vendors returned to the topic list without an automatic refusal when they had no permits. With Collins and Franklin held, the chooser offered those two permits and the decline option. Bramford refused Collins without changing cash or inventory, bought Franklin for $50, and returned to the topic list. After removing the remaining Collins permit, reasking cleared the old choices. Normal courthouse input and save/reload remain on the checklist.

### Travel walkway screen boundary

- **Reproduction.** In AGS 3.6.3.17, start on the travel walkway (room 36) at `(620, 160)` with destination unset and move right at the walkway's normal speed. The exit fired at x=746, but the unknown destination left the vendor in the walkway. The vendor crossed the floor's right edge, fell below the room, and remained off-screen when turning left.
- **Fix and validation.** Unavailable destinations now return to the travel map. A vendor restored below the walkway resumes at its entrance. Seeded AGS runs verified the unset and closed mall destinations return to the map, both valid exits still reach Franklin, and turning back before the right exit stays on the pavement. A save restored at `(730, 520)` recovered to `(21, 160)`. The normal map and walking flow remains on the checklist.

## Remaining natural-play checks (full playthrough checklist)

Seeded engine validation is recorded in each fix entry. These checks cover additional normal-play paths that have not been validated yet. For a failure, record the character, day and time, location, and what happened, and keep a save from just before it if available.

### Buy or Talk menu

- [ ] **U2 — Disabled sale button.** Trigger the Buy or Talk menu with sale option 3 off. Confirm the button is gray, cannot be clicked, and does not open the sale dialogue. Repeat with sale option 3 on and confirm the sale action works. The code now sets Enabled/Clickable with the option and guards the handler; normal UI verification remains pending.

### All vendors

- [ ] **Travel walkway — Turn back near the right edge.** Pick a destination on the map and choose to walk. Near the right edge, turn left and confirm the vendor can walk back to the origin. Repeat and continue right to the selected destination. Try with a cart in tow and, if available, load a save made after the vendor fell below the walkway and confirm walking resumes at the entrance.

- [ ] **Bramford — Ask about Permits at the courthouse.** Learn the Permits topic and ask Bramford before acquiring a permit he considers. Confirm he finishes speaking and returns control to the topic list without the vendor declining automatically. Return with Collins and a permit he buys, such as Franklin. Verify only held permits are offered and “Not right now” can be chosen. Offer Collins, confirm the refusal leaves cash and stock unchanged, then sell the other permit for $50. Save and reload, then ask again to confirm the sold permit is absent.

- [ ] **R1 — Open the register during the key swing.** Start a cash sale through normal play. Click the key repeatedly during its initial swing, click again after it settles, and keep clicking while the drawer opens and the cash slides in. Confirm the order stays active with the cash intact. Make change and close the drawer, then complete a second sale. Repeat while holding the left button across each animation boundary. Releasing it should leave the register waiting for a fresh click.

- [ ] **Kyam's repeat orders.** Serve Kyam once, then offer only Pipeline Crest and Pipeline Rinse at different affordable prices. On return visits where he asks for whatever is available, confirm that he can pick either drink. Complete a sale for each and verify preparation, register price, and the stock deduction match the item he named.
- [ ] **U3 — Price menu paging and customer selection.** Stock 15 or more products through normal shopping, equipment purchases, and baking. Open the price panel, move between pages, and open an editable item on page two. Complete a customer order for a product beyond the first 14. Sell out of a specialty batch and verify its row disappears, paging goes away when the menu drops to 14 products, and save/reload preserves the available products. A seeded AGS run passed selection, dispatch, paging, and depletion checks.
- [ ] **H1 — Refuse a topping and complete a plain fallback sale.** As Logan (F2 at character selection), set a topping price high enough to provoke refusal. A customer who declines the order should leave without opening preparation or consuming stock, and the next customer should greet normally. A customer who chooses a plain hot dog should stay queued, prepare at the base price, and complete checkout once. Include an unavailable topping and sauerkraut's plain fallback. Seeded engine checks covered negotiation, queue state, and preparation entry; normal input and completed checkout remain to be checked.
- [ ] **H1 — Match Logan’s topping quote and register price.** Set a hot dog to $1 and chili to $0.01 in the price menu. Confirm an accepted Chili Dog quotes the one-cent surcharge and rings up at $1.01. Set chili and jalapenos to $0.25 each, set the other toppings to free, and verify a customer who accepts an Everything Dog sees $1.50 in the dialogue, at checkout, and in the income log. Repeat with a paid sauerkraut offer and confirm it is charged and used only when accepted. Seeded checks passed. Verify with normal customer arrivals and register input.
- [ ] **F1 — Normal hot-dog sale stock flow.** As Logan (F2 at character selection), buy buns and complete plain and topped hot-dog sales. Each completed dog should consume one bun and one hot dog. Save and reload with one bun left, sell it, and confirm the bun item disappears and another hot-dog order is unavailable. Buy more buns and confirm sales resume. Refused and cancelled orders should leave stock unchanged. Seeded engine checks covered all seven checkout variants and last-bun cleanup; normal input, restocking, save/load, and the next order remain to be checked.
- [ ] **F1 — Normal bun inventory flow.** Buy buns, eat down to the last one, save and reload, then eat it. Further eating must not grant nutrition or drive stock below zero. Buy another box and confirm eating works again. Also eat a whole hot dog with one bun and confirm the bun item disappears. Seeded tests covered eating and exhaustion, but used seeded stock rather than a purchase or loaded save.
- [ ] **N1 — Natural cat-search playthrough.** On day two, visit the motel office before Su Chin comes out and again after she appears; verify her conversation and cat-search progression, including after save/reload. Seeded engine scenarios verified the sequence and recovery from a missing-character save.
- [ ] **N2 — Natural custody and school schedule.** After Seth's Saturday pickup, close the inventory menu, save/reload, and reenter the house. Confirm Laura stays away. On a weekday with custody, verify menu close places Laura at the door and complete the school dialogue and trip.
- [ ] **N2b — Natural Saturday handoff.** Save on Friday night with Melanie retaining custody. On Saturday, check that Laura does not offer a school trip. Leave and reenter the house before 8 a.m., then stay home to see Seth collect Laura once at 8. Reload the Friday save and be out at 8 a.m. Confirm Laura is with Seth when Melanie returns and the scene does not replay. Visit the school at 4 p.m. and confirm Laura is absent.

### Andrus

- [ ] **T1 — Resume the tutorial after a passerby conversation.** Start a new game as Andrus and stock the newspaper stand. When Timothy prompts you to open the menu, speak to Bramford or another nearby character and end the conversation. Ask for the reminder at the stand, then open the menu, set the paper price, and close it. Timothy should deliver both the reminder and the feedback. Try a low or high price first and confirm the menu can be reopened. Correct the price to $1, receive the Franklin permit, continue to the motel, and complete the first newspaper sale.

### Melanie

- [ ] **G1 — Wake up to Rebecca's breakfast.** Finish Melanie's opening tutorial, then go to sleep late enough to wake after 8 a.m. on Monday before the first school pickup. Finish Rebecca's dialogue and confirm she walks downstairs to the kitchen without a script error. Repeat with a 5–6 a.m. wake or return home and confirm her usual early morning route still runs.
- [ ] **Americano fallback for Thales and Johns.** Open Melanie's stand with Americano and another item on the menu and brewed Coffee unavailable. When each officer asks for coffee, confirm an affordable Americano opens preparation once with the officer still queued, then complete checkout. Repeat with an expensive Americano and confirm the officer leaves without opening preparation or using a cup, and the next customer can order. Include the permit-check and ordinary visits if available.

### Vinny

- [ ] **B1a — Natural preparation quiz flow.** With exactly four entries on the menu, accept cream cheese and PB+J orders and verify the choices fit and advance to assembly. Seeded preparation tests passed; normal customer-driven flow remains to be checked.
- [ ] **B1b — Cream cheese from purchase through checkout.** As Vinny, buy cream cheese, set Plain Bagel to $1 and the topping to $0.50, and serve a customer who accepts it. Verify the quiz says “Cream Cheese,” the register and income log show $1.50, and checkout uses one bagel and one portion. Repeat with homemade cheese while both sources are stocked. Save and reload with one portion left, sell it, and verify the next customer falls back to a plain bagel when both stocks run out. Repeat with a free topping, a declined surcharge, and an order that times out before checkout. A declined topping or timeout should leave cheese stock unchanged.
- [ ] **R4 — Natural Alice register-upgrade flow.** Buy the battery and register, then verify change hint during a sale, after a wrong answer, after timeout, and after save/reload. Seeded tests validated the purchase and display behavior.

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
