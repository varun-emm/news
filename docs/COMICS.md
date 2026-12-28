# Comics section: handover

Two comic strips, **Aarav** and **Hijo**, replace the daily Hindi phrases in the NEWS app (v4.19).
50 strips are included: 25 Aarav and 25 Hijo. Varun approved the first seven on 27 Dec 2026, then asked for the rest
and a new haircut for Hijo.

## What Varun asked for
- Python-drawn strips, six panels each, telling **one continuous story** (not six separate jokes).
- Hinglish in Roman letters, Gen Z tone. Tapping a bubble switches it to English; tapping again switches back.
- **Aarav:** Gen Z, curly hair, fun, flirty, teasing. A playboy type, not a love story. The women always answer back.
- **Hijo:** Gen Z, side fade with spiked top, extrovert, friendly charm. His stories shuffle between making friends
  anywhere, social skills, friend-group plans and light flirting.
- In the app: panels swipe sideways; one Aarav and one Hijo strip a day in the feed, plus a Comics tab with all of them.
- The Hindi cards, levels and Hindi chat practice are removed.

## How it works
| File | What it is |
|---|---|
| `comics.json` | The list: id, character, title, card colour. Oldest first |
| `comics/<id>.json` | One strip: six panels, each `{alt, svg}`. Loaded only when its card is near the screen |
| `tools/comics/stories.txt` | Short scripts for Aarav 05 to 25 and Hijo 04 to 25. **Add new strips here** |
| `tools/comics/stage.py` | Turns a script into drawn panels: positions, gestures, props |
| `tools/comics/strips.py` | The first seven strips, plus the build command |
| `tools/comics/kit.py` | All characters, places, props and speech bubbles |

In `index.html`, search for `comic`: `loadComics`, `comicsToday`, `comicEl`, `fillComic`, `flipBubble`, `comicTap`.
- The day's pair sits after the 5th and 10th news stories. `comicsToday()` picks by date, starting from strip 01 on
  27 Dec 2026, and starts again after strip 25. It works for past days too.
- Hindi cards saved earlier still open in Saved (`isOldHindi`).

## Adding or changing strips
1. Edit `tools/comics/stories.txt`. The format is explained at the top of the file.
2. Run `python3 tools/comics/strips.py`. It names the line if something is wrong, and warns about tight bubbles.
3. Look at the new panels, in both languages, before publishing.
4. If you changed a strip that is already live, raise `VERSION` in `index.html`, or phones may keep the old drawing.
5. Run `APP_CHANGE_APPROVED=1 python3 tools/check.py`, then commit.

New strips join the daily rotation by themselves. The daily build must not touch comics.

## Left to do
- Varun's 4 AM task may have its own instructions that mention `hindi.json`. Remove that part, or it may be created again.
- `docs/mba-deck.md` plans a test with Hindi questions from the old phrases. It needs a new source; ask Varun
  (comic dialogue would work).
- Tested in a phone-sized Chrome window, not on a real iPhone. Check swiping and tapping on Varun's iPhone 15 Pro Max.
