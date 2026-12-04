# Repository Guidelines

## Project Structure & Modules

This repository contains the Cart Life Adventure Game Studio (AGS) project. The editable game project and source are in `cartlife/`; open `cartlife/Game.agf` in AGS to work on it. AGS script modules use `.ash` and `.asc`, room definitions and room scripts use `.crm` and matching `.asc` files, and supporting art, fonts, audio, and engine resources live alongside them or in folders such as `fonts/`, `Speech/`, and `resources/`. `readmeimages/` contains images used by the legacy root-level readme. There is no separate test directory.

## Build, Run, and Test

Install Adventure Game Studio 3.6.3.17 (the verified release in the AGS 3.6 series), then open `cartlife/Game.agf` and use AGS to compile and run the game. If the sprite archive is missing or needs to be rebuilt, extract the multipart `cartlife/acpsprset_DECOMPRESSME.part*.rar` files as described in `README.md`. No automated test or lint command is configured; validate changes by compiling and exercising the affected game flow in AGS.

## Coding Style & Naming

Follow the existing AGS conventions and the README's PSR-2-inspired guidance: use consistent indentation, readable spacing, descriptive names, and braces/line breaks consistent with nearby code. Preserve the established module and room naming patterns (for example, `GlobalScript.ash` and `room23.asc`). Keep edits focused, and avoid reformatting unrelated legacy scripts or changing generated/binary assets without a specific need.

## Testing Guidelines

Compile the complete project in AGS after script, room, or project-file changes. Play through the relevant scene or interaction and check that the game starts without new compiler or runtime errors. For asset-only changes, verify the asset loads in the intended room or interface. Record manual validation steps in the pull request; there is no formal coverage requirement.

## Commits and Pull Requests

Format every commit subject as `type: summary`, for example `fix: prevent customer queue overflow`. After a blank line, include a bulleted commit body with each item phrased in the past tense, for example `- Added a new button`.

Add a DCO sign-off to every commit (`git commit -s`), as required by `README.md`. For bug fixes, verify that every new commit carries its author's `Signed-off-by` trailer before pushing or opening a pull request. Use `git log <base>..HEAD --format="%h %s%n%(trailers:key=Signed-off-by)"` to audit the branch. Pull requests should explain the issue and change, link a related issue when available, list AGS build/manual checks, and include screenshots for visible changes. Call out any new or modified binary assets.

## Configuration and Assets

Keep local editor state and machine-specific settings out of commits. Respect the licensing notes in `README.md`, especially its restrictions concerning included music and fonts; confirm redistribution rights before adding or replacing third-party assets.

## Known Bugs

Review `KNOWN_BUGS.md` before investigating reported defects. Treat historical reports as unverified until reproduced, and update the ledger with reproduction details and validation when fixing an issue.
