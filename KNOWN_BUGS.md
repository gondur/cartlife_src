# Known Bugs and Fix Status

This ledger collects historical player reports and notes found in the repository. Reports date mostly from 2013–2014. They have not been reproduced against the current game build. “Unverified” means there is no confirmed fix or current reproduction result; a workaround is not a fix.

## Reports from GitHub Issue 2

Issue: [Combined bugs collected on Steam](https://github.com/gondur/cartlife_src/issues/2) (still open when reviewed). The issue links the reports below. Its commenter asks for individual, detailed bug reports; no fix is recorded there.

| Bug / report | Report details | Status |
| --- | --- | --- |
| Cream Cheese cannot be added | [Steam discussion](https://steamcommunity.com/app/233390/discussions/0/630800447122568723/): As Vinny, a player had purchased cream cheese and carried it during sales. Accepting a customer’s request still charged for a plain bagel, and the player could not apply the cheese. A reply calls this a bug and says it would not be fixed. | Reported; current behavior and fix status unverified. |
| Upgraded register does not make change automatically | [Steam discussion](https://steamcommunity.com/app/233390/discussions/0/846960628352578130/): A player says the upgraded register still required manual change-making, including in a new game. Replies also report too little cash in the drawer, a five-bill limit per transaction, and bills unavailable on the next transaction after timing out. | Reported; no confirmed fix. |
| Missing change / Georgetonian papers | [Steam discussion](https://steamcommunity.com/app/233390/discussions/0/630800445757699911/): The original post broadly lists register upgrade, change, and Georgetonian problems without reproducing steps. | Reported; specific cause and fix status unclear. |
| Change vanishes from register | [Steam discussion](https://steamcommunity.com/app/233390/discussions/0/846963165547891649/): A player says drawer change disappears while making change for a customer. A reply reports that switching denominations worked and speculates the game rejects inefficient combinations. | Reported; denomination workaround is unconfirmed and not a code fix. |
| Character disappears; interaction unavailable | [Steam comment](https://steamcommunity.com/app/233390/discussions/0/630800445757699911/#c540733523835423941): A player says Su Chin disappears after Andrus enters and exits the motel office on day two, preventing progress. Another linked [comment](https://steamcommunity.com/app/233390/discussions/0/810923021692004699/#c810924134009413301) mentions being unable to talk to the woman outside while looking for Mr. Dombrovski. | Reported; current behavior and fix status unverified. |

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

The project history documents AGS 3.4 compilation and a 32-bit color change for modern display compatibility. These are project/build improvements, not confirmed fixes for the gameplay reports above. No issue 2 report is marked fixed by the issue discussion or repository notes reviewed so far.

### Baseline room compilation: undefined `SetGlobalInt` (2026-12-03)

- Build: this checkout, project version `0.0.0.1`, AGS Editor `3.6.3.17`.
- Reproduction: compile an isolated copy of `cartlife/Game.agf` with `EnforceObjectBasedScript=True`. AGS fails to save `room1.crm` with `room1.asc(131): Undefined token 'SetGlobalInt'` and exits with code 1.
- Expected: the room compiles with the legacy global-integer functions used throughout the game available.
- Cause and change: object-based scripting enforcement hides the legacy API declarations. Set `EnforceObjectBasedScript=False` in `Game.agf`, restoring the existing engine functions and shared global-integer storage without changing room logic.
- Additional baseline blockers exposed by the first rebuild: `CustomFunctions.asc:9451` had a duplicated `"); blab1();` suffix causing an unterminated string, and `GlobalScript.asc:667` prematurely closed the Vinny startup branch, placing the later public-startup `if` outside `game_start`. Removed the duplicated suffix and the extra closing brace.
- Validation: an isolated copy of the updated project compiled successfully with AGS `3.6.3.17` (exit code 0); room 1 saved successfully. AGS still reports event-handler linkage warnings, including missing and unlinked handlers, which are outside this build fix. Runtime character-selection validation is pending; this is a verified compilation fix, not a verified gameplay fix.

## Updating This Ledger

When a report is reproduced or fixed, add the game version/build, steps to reproduce, expected and actual results, and the validating test. Change a status to **Fixed** only after the fix is verified in the game; record workarounds separately.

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
| Hotdog bun quantity exploit | [I get drawn in too easy…](https://steamcommunity.com/app/233390/discussions/0/810920513823056704/): A reply says eating hotdog buns gave unlimited buns, describing it as one bug encountered in an otherwise completed Andrus playthrough. | Historical exploit report; fix status unknown. |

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
