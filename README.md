# cartlife_src
Source code to CartLife, by Richard Hofmeier.

About: https://en.wikipedia.org/wiki/Cart_Life

Cart Life is a simulation video game developed by Richard Hofmeier using Adventure Game Studio for Microsoft Windows released in May 2011. The game was added to Steam in March 2013 but later removed when Hofmeier released the full source code for free. The game is designed on a pixel-grid in grayscale, with minimal detail, to better allow the player to deduct the mood of each of the three vendor characters.

In Cart Life the player controls one of three street vendors, and attempts to run their shop whilst looking after their health, interests, and families.

The game was received well by critics, with particular praise for the relatable characters, though some critics criticised technical issues. In 2013 Cart Life won the Independent Games Festival Seumas McNally Grand Prize, Nuovo Award, and Excellence in Narrative award.

You will need [Adventure Game Studio](http://www.adventuregamestudio.co.uk/) to edit, compile, and run this.

## Binaries / Game Downloads

I put some binaries, as well as a clone of this repository, up on SourceForge:
https://sourceforge.net/projects/cartlife/

## Building

Cart Life was originally written in AGS 3.2.1. This checkout builds and runs on the AGS 3.6 series, with Windows build and gameplay checks verified on AGS 3.6.3.17. Open `cartlife/Game.agf` in the AGS editor to compile and run the game.

You will need to decompress the multi-part .rar file `acpsprset_DECOMPRESSME.*.rar` to get teh acpsprset, which is the sprites file.

## Contributing

There are quite a few bugs people have discovered in CartLife; you are invited to document these in detail, and/or do anything towards solving them.  Open an "issue" here on GitHub.  There are some things referenced in forums on Steam, etc., which may be a useful place to start: https://github.com/gondur/cartlife_src/issues/2

The code is quite messy and needs lots of refactoring, and even just formatting to be readable; as RH notes in the code:
```
// It's clear that, at the time of making this game and writing all of this mind-cancer-inducing code, I was
// new to scripting and was only guessing at how to make things work. What takes cart life hundreds of thousands
// of lines of scripting could be done in a few dozen by a more astute author. But, despite the immeasurable shame
// I feel when I glance back over this shit, I remember that I only learned what I know through looking at the
// attempts made by other authors. If they hadn't granted me the chance to peek under the hoods of their creations,
// I could never have even started to forge my own. It's my dearest hope that any of this is of use to someone.
// BEST OF LUCK, PIONEER!
// -Richard
```

I am following something akin to the PSR-2 standard (as close as practicable in this language) as a style guide and standard to follow when going through this code. http://www.php-fig.org/psr/psr-2/  

Please add a Signed-off-by line, in the following format, to the end of each of your commit log messages to certify that you adhere to the requirements of the [Developer Certificate of Origin](https://julien.ponge.org/blog/developer-certificate-of-origin-versus-contributor-license-agreements/) below:
```
Signed-off-by: Vinny Bagelman <vinny.bagelman@example.com>
```
You must use your real name and email address in the Signed-off-by line. If you have correctly set your Git [user.name and user.email variables](https://git-scm.com/docs/git-config#Documentation/git-config.txt-username), you can then use the Git [commit command's -s option](https://git-scm.com/docs/git-commit#Documentation/git-commit.txt--s) to automatically add the Signed-off-by line.

## Developer Certificate of Origin:

Developer Certificate of Origin
Version 1.1

Copyright (C) 2004, 2006 The Linux Foundation and its contributors.
1 Letterman Drive
Suite D4700
San Francisco, CA, 94129

Everyone is permitted to copy and distribute verbatim copies of this
license document, but changing it is not allowed.


Developer's Certificate of Origin 1.1

By making a contribution to this project, I certify that:

(a) The contribution was created in whole or in part by me and I
    have the right to submit it under the open source license
    indicated in the file; or

(b) The contribution is based upon previous work that, to the best
    of my knowledge, is covered under an appropriate open source
    license and I have the right under that license to submit that
    work with modifications, whether created in whole or in part
    by me, under the same open source license (unless I am
    permitted to submit under a different license), as indicated
    in the file; or

(c) The contribution was provided directly to me by some other
    person who certified (a), (b) or (c) and I have not modified
    it.

(d) I understand and agree that this project and the contribution
    are public and that a record of the contribution (including all
    personal information I submit with it, including my sign-off) is
    maintained indefinitely and may be redistributed consistent with
    this project or the open source license(s) involved.

## License:

CART LIFE'S FREE LICENSE: Copyright (c) 2014 • Richard Hofmeier Permission is hereby and enthusiastically granted, free of charge, to anyone obtaining a copy of this software and associated documentation files (the "Software"), to deal in the software without restriction, including without limitation the rights to use, copy, modify, pervert, corrupt, manipulate, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

This doesn't include most of the music, of course, since it was composed and performed by people who aren't me. Please contact them for permission: MAT64: http://www.cervellomeccanico.com/ POCKETMASTER: http://www.pocketmaster.ch/ STU: http://stu.atari.org/ LO-BAT: http://www.lo-bat.be/

ALSO: This game uses the font "HOOGE" by Nicholay Dubina and Craig Kroeger, which I can't give you permission to use, probably. Best to ask Craig, instead. http://miniml.com/fonts/


## Changelog

- ##### Unreleased
    - Fixed Andrus's newspapers sometimes not being delivered. Taking the bus between 4 and 5 a.m. skipped past the 5:00 delivery, and waking before 3 a.m. on Friday expired the contract before it. Papers now arrive once a day at or after 5 a.m., and Friday's contract expires right after they arrive. Afternoon and evening naps no longer leave an extra free stack.
    - Fixed characters on the travel walkway suddenly growing to giant size. Clarence or a passerby already on the walkway lost their reduced scale when picked again as a passerby. They now keep it.
    - Fixed register and menu button animations being left running after room changes. The animation cleanup skipped the buttons of every window after the first, so they piled up and could trigger a "too many active buttons" error.
    - Fixed Andrus's Sunday out-of-memory crash and the autosave that crashed on every load. The game now creates about 110 times fewer temporary script strings per frame, avoiding a handle leak in AGS 3.6.3.17. `tools/repair_save_handles.py` repairs saves already affected.
    - Fixed the travel walkway right edge stranding vendors when a destination is unavailable. The exit returns to the map, and vendors saved below the walkway resume at its entrance.
    - Fixed Bramford's Permits dialogue automatically declining a sale when the vendor has no permits to offer. His Collins District option now shows an offer without a price.
    - Fixed a crash when Melanie wakes late for breakfast before the first school pickup. Rebecca now enters the house before starting her walk to the kitchen.
    - Fixed Laura's weekend schedule. School trips are available on weekdays, and Seth collects Laura at 8 a.m. Saturday whether Melanie is home or out.
    - Fixed Kyam always choosing the first item when asking for whatever is available on a two-item menu. Either item can now be ordered.
    - Fixed a passerby taking over Timothy's dialogue in Andrus's tutorial. Timothy now gives the newspaper pricing reminder and feedback after a street conversation.
    - Fixed random customer orders excluding items beyond the first 14 entries. The price panel now shows a second page for larger menus, and empty menus clear the previous order selection.
    - Fixed Logan's one-cent topping prices and Everything Dog totals. Customers see the same price in the quote and at checkout, and accepted sauerkraut is included in the sale.
    - Fixed the gray sale button still accepting clicks when selling is disabled; the button input and click handler now follow the sale option.
    - Fixed Vinny's cream cheese orders so purchased and homemade toppings appear in preparation and checkout at the agreed price. Each completed sale uses one portion of cheese.
    - Fixed Thales and Johns leaving the queue before Americano preparation. When they agree to an Americano at Melanie's stand, the agreed drink goes through pricing and preparation once.
    - Fixed hot-dog sales leaving bun stock unchanged. Plain and topped dogs now consume one bun per completed sale, and selling the last bun clears its inventory item.
    - Fixed hot-dog topping refusals opening preparation after the buyer left. Customers who fall back to a plain dog after rejecting the sauerkraut price now stay queued for their order.
    - Added missing buttermilk stock to the Superstore, enabling its existing $4.88 carton purchase. Store entry restores the stock for existing saves without adding duplicate entries.
    - Fixed closing Melanie's inventory menu bringing Laura home while she is with Seth. The menu now respects the existing custody flag; normal school-morning placement is preserved.
    - Fixed unlimited bun eating after the last hot-dog bun. Exhausted buns now disappear from inventory, stale nonpositive stock is cleared on use, and eating a whole hot dog requires positive stock.
    - Fixed build errors that prevented the project from compiling in AGS 3.6.3.17, including a legacy room scripting setting and two script syntax errors.
    - Fixed a crash when starting preparation for a bagel with a topping on a four-item menu. The quiz now picks wrong answers from valid menu entries and cancels safely if the menu is empty.
    - Shortened the cream cheese and PB+J quiz answers so they fit in both columns. A playtest as Vinny confirmed that a homemade cream cheese order could be prepared and sold with exactly four items on the menu.
    - Fixed a crash when a priority customer tried to join a full ten-person queue. Departing customers now leave the rest of the line in order, and closing the stand sends everyone in the queue away.
    - Fixed Vinny's cart marker so the map shows Collins District while the pushcart is inside Georgetown Machinery. The marker also refreshes when loading a saved game on the map.
    - Fixed the register key-jangling failure. Rapid clicks during the key swing, drawer opening, or customer cash slide no longer fail the sale. Bills and coins now reuse empty slots, and an interrupted sale clears the register for the next customer.
    - Fixed customer payments that fell short of the price or showed less cash than the register counted. Checkout uses whole cents and keeps the drawer open after a wrong amount so the player can correct it. Verified that Alice’s register upgrade shows the correct change after installation and after reloading a save.
    - Fixed a progression blocker in Andrus’s cat search. Su Chin remains available after a visit to the motel office, and the game can recover if she was already missing in a saved game.
    - Fixed toothbrushing ignoring WASD keys. A and D now alternate the brushing strokes, and S works as Down Arrow for the spit step. The arrow keys still work.
    - Fixed the coffee-making minigame ignoring WASD keys. A and D, W, and S now work alongside the arrow keys for each step.
    - Fixed the character-select carousel ignoring A and D. Both now move between characters alongside the arrow keys.
    - Fixed the W and S keys bypassing open-menu checks that the arrow keys respected in room scripts. The Up and Down keys now behave the same for both key sets.
    - See [Known Bugs](KNOWN_BUGS.md) for reproduction steps, validation results, and open reports.

- #####  "Open Sores" 0.1 - 2017-06-30
    - Now compiles successfully on AGS 3.4
    - Started reformatting / cleaning up code.
