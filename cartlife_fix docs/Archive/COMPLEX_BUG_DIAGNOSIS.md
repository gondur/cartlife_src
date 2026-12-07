# Finding the root causes of the complex Cart Life bugs

> **Archived.** Superseded by [FINAL_BUG_FIX_PLAN.md](../../FINAL_BUG_FIX_PLAN.md). Kept for the hands-on diagnostic procedures; the BUG_FIX_PLAN.md link below refers to the archived copy beside this file.

The investigation has since reproduced specific register, order, inventory and progression failures. Use [FINAL_BUG_FIX_PLAN.md](../../FINAL_BUG_FIX_PLAN.md) for current findings, bounded follow-ups and implementation order. The procedures below remain supporting diagnostic instructions.

This is a practical investigation guide for **AGS 3.6.3.17**, the editor/engine version selected for this work. The project historically targeted 3.4.0; do not downgrade or switch engine versions midway through a comparison. Record migration/build problems separately from gameplay failures.

This guide expands the unresolved cases in [BUG_FIX_PLAN.md](BUG_FIX_PLAN.md). The historical reports in [KNOWN_BUGS.md](../../KNOWN_BUGS.md) remain unverified. The instructions and code examples below have not been exercised in AGS. This document adds no instrumentation or gameplay changes to the project.

## 1. What you are trying to produce

For each bug, aim to collect these four things:

1. A save and short sequence of actions that reliably produces the failure.
2. A trace showing the **first incorrect state transition**, including the function or branch that caused it.
3. A small explanation connecting that transition to the visible failure.
4. A controlled comparison: change only the suspected cause, rerun the same sequence, and show that the failure disappears without breaking the intended neighboring behavior.

Finding a suspicious line is a lead. Teleporting a missing character back or resetting a flag is a workaround until you can explain why the character or flag became wrong.

Suggested order: Su Chin, Laura, animation-related crashes, shop-closing crash, movement lock, NPC scaling. If you lack a movement/scaling reproduction, park those cases rather than searching every room.

**Timebox:** allow about 30 minutes for setup, then 30–45 minutes for the first pass on each case. If a report cannot be reproduced, or tracing expands into unrelated systems, save the evidence and move to the next case. Spend a second session only when the first pass has produced a repeatable trigger or a specific branch to test.

## 2. Establish one baseline

1. Save your current work and record `git status --short` and `git rev-parse HEAD`. There are already local project/script/editor changes in this workspace; preserve them. Use an independent copy or branch for diagnostic edits, keeping the exact game assets needed to build it.
2. Open `cartlife/Game.agf` in **AGS 3.6.3.17**. Record the version from the editor and the runtime version actually used. The project-file header alone does not prove which executable you ran.
3. Compile and run before adding diagnostics. If compilation fails, record and resolve that baseline problem separately. One earlier source lead is the stray trailing quote/duplicate fragment around `CustomFunctions.asc:9451`; check whether it remains in your current source rather than applying an old line-number edit blindly.
4. Use a fresh game under this build. Make saves through the normal game save flow at safe points immediately before the scenario. Keep an untouched copy of each checkpoint. Old-version saves are separate compatibility tests, not the initial baseline.
5. Record character, game day, clock time, location, plot stage, cart state, recent travel, and which debug options were used. Check `superd` and `cheatbiking`: direct-flight startup code can bypass the progression you are trying to test.
6. Use **F5** to run with the script debugger. Toggle a breakpoint on an executable line with **F9**, step into with **F11**, and resume with **F5**. Scroll Lock interrupts at the next executed script line. For timing-sensitive problems, also rerun without breakpoints. [AGS debugging controls](https://adventuregamestudio.github.io/ags-manual/Debuggingfeatures.html)
7. Open the editor's Log Panel and make sure Script messages at Info level are visible. `System.Log` is available in 3.6.3.17, and the panel can copy its messages. Copy/save the output before starting another debug session; the panel normally clears between sessions. [System.Log](https://adventuregamestudio.github.io/ags-manual/System.html), [Log Panel](https://adventuregamestudio.github.io/ags-manual/v3/EditorLogPanel.html)

Do not enable the existing cheat controls wholesale to inspect state. In `GlobalScript.asc`, the X-key handler inside the `cheatbiking` block can give inventory and replace the customer/queue. The F1 “Button Killer” changes animations. Either can alter the bug being investigated. Read their displayed values through passive tracing instead.

## 3. Add a small, passive trace

### Set up the helper

Create a temporary script module called `DiagnosticTrace` through the AGS editor. Put it above scripts that call it, including `CustomFunctions`. Use this in its header:

```ags
import void TraceEvent(String eventName, String details);
```

Use this in its script:

```ags
int traceSequence;

void TraceEvent(String eventName, String details)
{
    traceSequence++;
    String line = String.Format("%d | %s | %s",
                               traceSequence, eventName, details);
    System.Log(eLogInfo, "%s", line);

    File *traceFile = File.Open("$SAVEGAMEDIR$/cartlife-trace.log", eFileAppend);
    if (traceFile != null)
    {
        traceFile.WriteRawLine(line);
        traceFile.Close();
    }
}
```

Compile immediately, then add one call at an existing safe initialization point to confirm both outputs work. Create or recreate your scenario checkpoints with this instrumented build; adding script state can make earlier saves incompatible. The log file is in the game's configured save directory, not necessarily the project directory. Appending preserves earlier runs; copy/rename the file between experiments so that each has a separate record. Closing after each event commits that event to disk and avoids retaining a file handle across save/load. [AGS file logging](https://adventuregamestudio.github.io/ags-manual/File.html)

For example, add this immediately before and after an existing Su Chin room assignment, changing the event label each time:

```ags
TraceEvent("room7.leave.before-suchin-removal", String.Format(
    "playerRoom=%d suchinRoom=%d plot101=%d time=%d:%02d",
    player.Room, Suchin.Room, GetGlobalInt(101), milhour, minute));
```

The helper accepts text so each calling script can include its own local variables. Do not move room-local state into globals just to log it. Add calls inside existing event handlers; do not create duplicate handlers with the same name.

### Rules that keep the trace trustworthy

- Record a manual run name such as `N1-office-A`, build/version, and whether the run started fresh or restored a checkpoint. A saved sequence counter can rewind on restore; event numbers alone are not unique run IDs.
- Start with event boundaries, assignments, and values that change. Include the script/function or branch in each label. A once-per-loop observer can detect a change but may miss several writes in the same loop; add before/after calls at the suspected writers once localized.
- Log before and after room changes, plot/custody changes, clock jumps, conversation starts/ends, and animation cleanup. Do not add `Wait`, `Display`, `Random`, animation changes, inventory grants, or teleports to the passive trace.
- Where a run depends on random selection, log the result already chosen by the game. Do not assume reloading guarantees identical random outcomes; compare the actual selected branch/customer in failing and control runs.
- **Do not add an extra `IsTimerExpired()` call to inspect a timer.** Its true result is consumed once. Log inside the existing expiry branch and next to existing `SetTimer` calls instead. This matters especially for Laura's timer 4 and the tutorial's timer 11. [AGS timer behavior](https://adventuregamestudio.github.io/ags-manual/Globalfunctions_General.html)
- File writes and stepping can affect timing. For frame-level movement/animation tests, switch the helper to `System.Log` only or use a short in-memory capture and dump afterward. Keep the normal state-changing code unchanged.
- Verify the same symptom with tracing disabled. If only the instrumented build fails, investigate the instrumentation before claiming a game bug.

Use this PowerShell search pattern to find writers, then label each relevant one:

```powershell
rg -n 'Suchin\.(ChangeRoom|Transparency|Clickable)|SetGlobalInt\(101' cartlife --glob '*.asc'
```

## 4. N1: Su Chin disappears or the cat-search interaction is unavailable

**Starting points:** `room7.asc` entry handler near lines 63–69, `room_Leave` near 781–783, broom interaction near 571 onward; `room28.asc` office entry/exit; `GlobalScript.asc` Su Chin stand-visit branches near 4651–4682; `CustomFunctions.asc` cleanup in `places()`. Search by function/text because edits move line numbers.

### A. Reproduce with one controlled difference

1. Play Andrus normally to day two and save outside the motel before the office visit. Record the actual plot value; “day two” alone is not enough.
2. **Run A:** enter the office, exit normally, return to Su Chin's previous position, and attempt the reported interaction. Record where she is and what prevents progress.
3. Restore the checkpoint. **Run B:** stay outside for approximately the same in-game time, then try the interaction without visiting the office.
4. Restore again. **Run C:** make the office round trip, then visit the newspaper stand during the recorded stand-visit window. This tests whether she is intentionally available through a different route.
5. Repeat the failing route twice more. If none fail, stop after the initial timebox and preserve the exact states that were tested.

### B. Trace the ownership of her location

At every relevant room entry/exit and Su Chin assignment, record:

| State | Values |
| --- | --- |
| Progress | `GetGlobalInt(101)`, 106, 11, 26, 426, `kickedout` |
| Schedule | `dayspassed`, `dayofweek`, `hour`, `ampm`, `milhour`, `minute` |
| Locations | player/previous room, Su Chin/George/Stand rooms; Su Chin x/y |
| Presentation | Su Chin transparency, clickable state, view/loop, moving state |
| Interaction | `salebuyer`, active dialogue GUI, actual proximity condition results |

1. Break at `room7.room_Leave`. Confirm whether the existing cleanup moves Su Chin to room 1.
2. Continue to exterior reentry. Log the **individual results** of the spawn conditions: plot >=13, daytime, George absent. A single “spawn failed” message is insufficient.
3. If she is present but cannot be spoken to, trace the distance, room and plot checks in the interaction branch. Separate “not present,” “invisible/offscreen,” and “interaction disallowed.”
4. If the normal route is a stand visit, check its complete time gate. The inspected code requires `milhour > 8`, `milhour < 17`, and `minute >= 25`, plus a matching odd plot value and player/Stand room match. Do not interpret this as just “any daytime.”

### C. Decide what the evidence proves

- **Removal without a valid return:** show the last writer that removes her, the return branch that is expected for that plot state, and the exact false condition that prevents it.
- **Presentation failure:** show that location/progression is valid but a specific visibility/view/position writer leaves her inaccessible.
- **Interaction failure:** show the first failed interaction predicate despite the intended scene state.
- **Intentional schedule:** if a supported route remains available, document that route and the confusing presentation; do not call absence alone a progression lock.

Test a narrowly scoped correction against the office round trip, no-office control, stand visit, cat-search progression, and neighboring before/after-hours states. A successful forced teleport is not sufficient proof.

## 5. N2: Laura's Saturday, school, and custody states disagree

**Starting points:** `room2.asc` regular placement near 84–96, Saturday timer setup near 127–129, `setharrives()` near 282, timer expiry near 437; `room38.asc` pickup setup near 38–43 and 86–117; `CustomFunctions.asc:StartSchoolTalk`; `GlobalScript.asc` menu close near 4233 and bus midnight rollover near 12515/12620.

### A. Write the intended schedule before changing it

1. Make a simple table of where Laura should be on Friday evening, Saturday morning, after Seth's pickup, and Sunday. Base it on in-game dialogue and the actual progression state.
2. State whether Saturday school should be offered at all. Record any ambiguity as a design question.
3. Separate “permanently lost custody,” “visiting Seth for the weekend,” “at school,” and “picked up today” in your notes. The current code reuses `mel_lostcustody` for a weekend visit; its name alone does not establish the intended behavior.

### B. Create a short comparison matrix

Save Friday evening or immediately before Saturday pickup, using normal progression. Restore the same checkpoint for each row:

| Run | Change only this action | Check |
| --- | --- | --- |
| A | Remain at home until Seth's event | Does pickup happen once and put Laura in the expected state? |
| B | Leave/reenter home before the event | Is timer 4 restarted, canceled, or delayed by reentry? |
| C | Open/close the main menu at 7 a.m. | Does menu closing incorrectly place Laura at the door? |
| D | Attempt the offered school trip Saturday | Is it offered legitimately, and which writer moves Laura? |
| E | Cross midnight via ordinary time, then via bus travel | Do daily flags and clock values reset differently? |

Run E is a separate rollover test if the earlier rows already isolate the bug. Do not test every combination initially.

### C. Trace before and after every relevant write

Record `melplot`, `mel_lostcustody`, `mel_pickeduptoday`, `firstdayhome`, `SchoolTalk`, `cellalarmed_go2school`, `cellalarmed_pickup`, Laura/player/Seth rooms, and all clock/day fields. For file-scope variables unavailable to the room/module caller, log them in their owning script rather than inventing imports.

1. Label ordinary house placement, Saturday timer start/cancel/expiry, `setharrives` entry/exit, menu-close relocation, school travel start/end, and midnight rollover.
2. Find the first point where Laura's room and schedule flags disagree. Then find the last writer of each conflicting value.
3. Check whether a later generic placement overwrites a correct weekend placement, or a generic interaction ignores an already valid weekend/custody state.
4. Check clock jumps independently. The earlier source has `hour=4`, `ampm=1`, but `milhour=15` in one school-return path. Determine when the next clock update reconciles this and whether a schedule branch runs before that update.

**Root cause is established when:** the trace shows the exact event that creates the contradiction and a specific missing guard, overwritten value, or inconsistent clock update explains the subsequent wrong scene. Validate the narrow correction on weekday school, Friday/Saturday pickup, returning home, midnight travel, and the genuinely lost-custody branch.

## 6. C1a: “Too many active buttons” and Melanie's multi-customer crash

Treat these as separate reports until the same stack/trace connects them.

**Starting points:** `CustomFunctions.asc:TalkPop`, `StopPop`, `button_anim_killer`, and `places`; `GlobalScript.asc` F1 “Button Killer” loop near 6115 and bus animation cleanup near 12499/12605.

### A. Capture the actual failure first

1. Record the complete AGS error text and script stack. Copy the text if possible; also take a screenshot before dismissing it. Note room, customer, queued customer IDs, sale stage, and preceding menu/travel activity.
2. Try four short loops independently: consecutive successful sales; sales with a timeout; repeated dialogue/menu open-close; repeated bus trips.
3. For Melanie, compare one customer at a time with a queue of three if you can reach that situation normally. Record the exact action meant by “serving three customers.” Do not use the X-key cheat handler to construct the queue.
4. If the error is a null character, bad view/loop, or unrelated script exception, follow that error separately. Do not force it into the animation-limit hypothesis.

### B. Count animation lifetime, not just GUI visibility

In 3.6.3.17, `Button.Animating`, `View`, `Loop`, and `Frame` are available. A passive scan can inspect each GUI control as a button, skip null casts, and record animating buttons with GUI ID/name, visibility, control ID/name and animation properties. Reset the control index to zero **for every GUI**. [AGS button animation properties](https://adventuregamestudio.github.io/ags-manual/Button.html)

Take scans before opening, after opening, after closing, after animation completion, and after the next sale. A closing animation remaining active briefly is expected; compare equivalent settled points. Start with one cycle, then ten repeated cycles. An increasing settled count or a specific repeating animation that never gets cleaned up is stronger evidence than a high count in a busy scene.

### C. Test the newly identified cleanup-loop lead

Both `button_anim_killer()` and the F1 cleanup loop initialize `traget=0` outside the outer GUI loop and do not reset it for each GUI. Later GUIs can therefore have controls skipped. This is a concrete traversal problem, but its connection to a reported crash still needs testing.

1. Log which GUI/control pairs the existing cleanup actually visits, without changing the loop yet. Check callers to confirm whether that cleanup runs in the failing path.
2. Compare those visited pairs against a correctly traversed **passive** inventory of animating buttons.
3. In a separate comparison build, reset the control index for each GUI and rerun the same failure sequence. Preserve all other behavior.
4. Compare both settled animation counts and the crash. If the skipped buttons now stop but the same crash remains, record the traversal defect separately and continue from the actual error stack.

Setting `NormalGraphic` aborts a button animation; merely hiding its GUI is not the same cleanup operation. The manual also notes that animation changes button image assignments, so inspect normal/hover/pushed graphics after any eventual cleanup fix. [AGS Button.Animate behavior](https://adventuregamestudio.github.io/ags-manual/Button.html)

**Root cause is established when:** you identify the animation or invalid state that accumulates/persists, the omitted cleanup or invalid call that creates it, and the same controlled sequence stops failing after a narrow correction. If no script stack is provided, retain the engine build, complete error and last trace; an engine-level diagnosis may be necessary.

## 7. C1b: Shop-closing “fatality” crash

The source comment near `CustomFunctions.asc:9758` says this seemed fixed historically. Do not assume it is still present.

1. Save with Andrus's stand open and no active sale. Close it once; confirm the baseline works.
2. Repeat separately with an approaching customer, after a successful sale, after timeout, and with low vitality. Use normal gameplay to reach each state.
3. Trace `closeupshop()` entry/exit, every nested invocation, and before/after each player/lockup/Stand animation or follow operation. Record `readytosell`, `SaleInProgress`, `GetGlobalInt(52)`, queue, all three characters' rooms, views/loops/frames, moving and animating state, and player vitality.
4. If it fails, use the stack to find the first invalid call. Check character room mismatch, unavailable view/loop, reentry while already closing, and conflicting animation/follow ownership in that order of relevance to the stack.
5. Add a temporary assertion immediately before a **proven invalid** call if needed. `AbortGame` produces a message with script line numbers and a call stack; use it only in the diagnostic build. [AGS AbortGame](https://adventuregamestudio.github.io/ags-manual/Globalfunctions_General.html)

**Root cause is established when:** a particular closing sequence violates a documented precondition and correcting that transition prevents the same failure. A guard that simply skips closing is not enough. If no failure occurs within the first pass, record “not reproduced,” including the tested conditions, and keep the historical fixed comment as unverified.

## 8. M1a: Walking right makes it impossible to walk left

**Starting points:** `GlobalScript.asc` GUI movement gates near 3884, custom collision near 3910–4000, input/speed handling immediately afterward; the affected room's edge/region handlers and walkable mask.

1. First identify the exact room, character, x/y and cart state. If you cannot reproduce the report, use one bounded screen-edge exploration session, record the rooms tried, then stop.
2. Save several steps before the failing boundary. Record entering from the left versus entering from the right, holding versus tapping movement, and cart carried versus set up where supported. Change one condition per run.
3. For a short capture around the boundary, log loop order, raw left/right input, `xmove`, gravity, x/y before and after collision, viewport offsets, walkable-area query coordinates/result, room and previous room, and active GUI gates. Avoid disk writes every frame.
4. Identify the first failure category: input is not received; `xmove` is forced to zero; position correction cancels movement; a room transition fails; or a region repeatedly repositions the player.
5. Use the walkable-mask overlay if you have explicitly bound the appropriate AGS `Debug` command. Built-in debug shortcuts require their bindings and debug mode; this legacy game's custom handlers may differ. Preserve the same room/screen coordinate conversion used by the code and compare it with the actual viewport. [AGS debug services](https://adventuregamestudio.github.io/ags-manual/Globalfunctions_General.html)
6. Narrow the trace to the first writer that prevents recovery. In the editor inspect that room's mask, edges and relevant regions, then test both directions at the same location.

**Root cause is established when:** a specific input gate, mask/coordinate error or correction/exit branch explains the trapped position. Test the correction from both sides, with each supported cart state, and confirm legitimate exits still work. Do not globally clamp x/y as an initial experiment: it can mask the cause and break room transitions.

## 9. M1b: An NPC appears at full size

**Starting points:** NPC spawning in `GlobalScript.asc` near 5067–5296; all scaling assignments for the affected character in room scripts and cleanup.

1. Capture NPC identity, room, position, screenshot, and the preceding spawn/room transition. Without an identified NPC/room, stop after the first bounded search.
2. Trace that character only: room, x/y, `ManualScaling`, `Scaling`, view/loop/frame and spawn branch. Include each place that moves, reuses, or changes the character's scaling.
3. Compare a normal appearance with the oversized appearance at an equivalent position. Check whether manual scaling stayed enabled, a previous room's scale persisted, a different sprite/view was selected, or the room mask's scaling differs at that location.
4. If needed, reproduce a normal departure and second appearance to test whether state carries over between spawns.

**Root cause is established when:** the trace identifies the incorrect scaling/view state and its last writer or missing reset. Validate the correction for foreground/background appearances and subsequent room visits. Forcing every NPC to one fixed scale is not a diagnostic result.

## 10. T1: Optional follow-up if the tutorial still needs investigation

This was a bounded candidate rather than one of the four main complex groups.

1. Save at Andrus's first menu prompt. Compare opening/closing the menu immediately with talking to one passerby first.
2. Trace globals 100/101/107, room-local `timtrod`, `salebuyer`, the current customer ID if non-null, GUI visibility and the existing timer-11 start/expiry branches.
3. Break at `room5.asc` tutorial continuation near 301–310. Determine whether Tim's conversation owner is restored, the timer actually fired, and the expected plot/menu transition occurs.
4. Trace only the first divergent branch, then test a narrow correction with normal/high/low paper prices and the first newspaper sale. Do not add timer reads that consume the event.

## 11. Record the result and know when to stop

Use a separate folder per case/run outside committed game assets. Put the following record next to the checkpoint and log:

```text
Case and run:
Date / commit / local diff:
Editor and runtime: AGS 3.6.3.17 / [actual runtime]
Startup: fresh or save; debug/direct-flight options:
Checkpoint filename:
Expected behavior and basis:
Exact actions:
Actual behavior / full error / stack:
Reproduction count: [failures] of [attempts]
Last correct state:
First incorrect state, function and branch:
Trace event(s) showing the writer:
Hypothesis and what would disprove it:
One-change comparison and result:
Tracing-disabled comparison:
Neighboring flows checked:
Remaining uncertainty / next smallest experiment:
```

Stop and hand off when any of these applies:

- You cannot produce the failure after the bounded reproduction session.
- You have isolated a conflicting state but cannot establish the intended schedule/progression rule.
- The error occurs in engine code without an actionable script stack.
- Fixing one proven defect leaves a second distinct failure; keep separate evidence for each.
- Your next experiment would require rewriting several systems at once.

A useful handoff contains the exact build/diff, checkpoint, numbered actions, failing and control logs, screenshot/error stack, first divergent branch, and the next unanswered question. Include saves and their matching build; a save alone may not reproduce across diagnostic script/project changes. Remove or disable diagnostics and compile/play the affected flows before shipping a gameplay fix. Update `KNOWN_BUGS.md` with reproduction and validation evidence; leave status unverified when the run did not establish a current failure.
