# Andrus Playthrough 01 — Debugging Handoff

**2026-12-06 | Incomplete:** Sunday, week one; blocked by OOM on Continue. Tested build/revision not recorded. Reconcile `KNOWN_BUGS.md`, its full playthrough checklist, and applicable bug-fix plans with the evidence below. Keep untested scenarios pending; issue IDs are provisional.

## Existing fixes / checklist reconciliation

| Check | Disposition and evidence |
|---|---|
| R1 | Verified: rapid clicks and held mouse input across register animations; both sales completed. |
| U2 | Verified: Bramford (courthouse janitor) has a blank purchase-button area that ignores clicks; enabled merchant purchase works. Correct checklist appearance and use Bramford as the reproduction case. |
| Travel walkway | Passed without cart: turned back near right edge to origin, then reached destination. Cart and invalid-position save recovery untested. |
| T1 | Partial: passerby interactions unavailable during pricing tutorial. Timothy gave feedback, advanced to motel, first sale worked. Rejected-price path and interrupted dialogue untested. `room5.asc:315–340` accepts >$0.49 through $1.49; use $0.49 or less or $1.50+ for rejection (the suggested $0.50 was valid). |
| N1 | Partial: motel office locked during attempted reproduction; Su Chin and cat search progressed normally. Office-entry sequence and targeted save/reload untested. |
| Bramford | Partial: offered 5th and Franklin permit; after sale, asking again returned directly to topic menu. Player reported apparent pass; exact payout and reload persistence not separately confirmed. Collins refusal and multiple-permit cases remain pending. |

## New defects / investigation leads

### NEW-007 — Critical: persistent out-of-memory crash

Sunday newspaper sale: brief stutter, recovery, second stutter, crash. Restarting and selecting Continue as Andrus immediately crashes with OOM again. Initial error as reported:

```text
Out of memory in the active script:
in 'CustomFunction.asc', line 1148
from 'GlobalScript.asc', line 2880
```

Preserve Andrus autosave (slot 1, typically `agssave.001`), tested build/config and any `CrashInfo*.dmp`. Do not overwrite the save. Verify line mapping against tested build (`CustomFunctions.asc` in repo). Reproduce from affected save first; inspect allocation/loop behavior and whether bad state persists or is recreated on load. Save corruption or a leak is not established. Fix must allow the affected save to load and playthrough to finish (pay George $119 on Monday, enter motel room, reach credits).

### NEW-004 — High: intermittent missing newspaper deliveries

| Day | Conditions | Stack |
|---|---|---|
| Wed | Awake near stand across night/day transition; contract held; leaving/reentering did not help | Missing |
| Thu | Entered district at 6 a.m. | Present |
| Fri | Awake at 5 a.m. outside stand district; renewed contract before arrival | Missing |
| Sat | Woke at 8 a.m.; bus directly to stand | Present |
| Sun (inferred) | Woke at 6 a.m.; went directly to stand | Present |

`GlobalScript.asc:3948–3953`: exact 5:00 a.m. check, active contract, stack placement; Friday expiration in same block. Compare awake vs asleep clock processing, skipped minutes, stack placement/visibility and Friday renewal. Same-room occupancy is not necessary for failure; Friday contract state at exactly 5 a.m. unconfirmed. Sleeping through 5 a.m. appeared to work. Ensure one eligible delivery per day without duplicates or loss across save/load.

### NEW-006 — Medium: stuck Meadow

Friday, after morning contract payment, Meadow stood at the delivery location all day; papers were missing. Check NPC scheduling, special stand encounter and stale movement/dialogue state alongside NEW-004. Relationship unproven.

### Other findings

- **NEW-001:** Fourth and later dialogue lines slightly clipped at top; first noticed in tutorial. No dedicated screenshot.
- **NEW-003:** Wednesday display clipped (screenshot supplied in test chat). Check all weekdays; investigate with NEW-001 without assuming common cause.
- **NEW-005:** Toothbrushing accepts arrows but not WASD. Add equivalent inputs; audit other minigames.
- **NEW-002 (unconfirmed defect):** Could not sleep after recovering cat; recovered next day. Recurred with full rest bar after waking near nightfall. Verify sleep eligibility before changing behavior; consider explanatory feedback if intentional.
- **UI-001 (enhancement):** Andrus's stand has no map marker; add persistent stand-location marker.

Prioritize OOM recovery, then delivery/Meadow issues. Preserve remaining checklist coverage for later runs; do not mark this playthrough complete.
