# MBA learning deck + 5-day test (approved app change)

Varun asked for this feature. It is the ONE approved change to `index.html`. Build it once, in its own commit
(or PR), then go back to content-only daily builds. Keep the app's existing look: reuse the existing card,
tab, chat and colour styles; don't restyle or rearrange anything that already exists.

## What Varun asked for

> "A new learning card deck: this will be one section from a chapter from the MBA syllabus. After 5 days you
> keep an MCQ test card for MBA and Hindi combined to test my learnings."

## Content: `mba.json` (written by the daily build)

One lesson a day, walking through `docs/mba-syllabus.md` in order (S1, S2, … S182).

```json
{
  "date": "2026-12-17",
  "generatedAt": "2026-12-17T03:40:00+05:30",
  "index": 1,
  "code": "101",
  "chapter": "Principles of Marketing Management",
  "section": "Evolution of marketing",
  "title": "How marketing grew up: from 'make it' to 'make them want it'",
  "lesson": ["5–7 short plain-English points that teach the idea, one idea per line"],
  "example": "2–3 sentences applying it to a real company: Indian, healthcare or the case-study list where it fits",
  "terms": [{"term": "Production era", "meaning": "one plain line"}],
  "takeaway": "one line Varun can use at work tomorrow",
  "sources": [{"name": "Wikipedia: Marketing", "url": "https://…"}],
  "test": null
}
```

- **Index:** `index` = yesterday's `mba.json` index + 1 (or 1 if no `mba.json` exists yet). Read the section name from the syllabus.
- **Facts:** every fact, date and example must come from a page you read (Wikipedia, HBR, company pages, reputable outlets). List them in `sources` with https URLs. Use plain English and explain jargon.
- **Test days:** on every 5th lesson day (`index % 5 == 0`), also fill `"test"`:

```json
"test": {
  "title": "Week check: lessons 1–5 + Hindi",
  "questions": [
    {"from": "mba", "q": "…?", "options": ["A", "B", "C", "D"], "answer": 2, "explain": "one line why"},
    {"from": "hindi", "q": "What does 'Aaj kya plan hai?' mean?", "options": ["…", "…", "…", "…"], "answer": 0, "explain": "…"}
  ]
}
```

- **The test's questions:** 10 total.
  - 5 MBA questions covering the last 5 lessons. Read them from `archive/*-mba.json` plus today's lesson.
  - 5 Hindi questions on phrases from the last 5 days of `archive/*-hindi.json` (any level), e.g. phrase → meaning or meaning → phrase.
  - Each question has 4 options and exactly one correct answer (`answer` = 0-based index).
  - Mix the correct answer's position.
- **Archiving:** archive `mba.json` daily as `archive/<date>-mba.json`, like hindi.

## App: what to build in `index.html`

1. **Load** `mba.json`, or `archive/<date>-mba.json` for a past day, the same way `hindi.json` is loaded.
2. **Lesson card:** a new card type that looks like the other learning cards. It shows:
   - a header like "🎓 MBA · Day 1 of 182 · 101 Principles of Marketing Management";
   - the section title;
   - the lesson points, the example and key terms;
   - the takeaway, and source links.
3. **In the main feed:** place the lesson card once a day, as the second card after the first hospital story. Don't move or remove anything else.
4. **New tab:** add a "🎓 MBA" tab after the "🗣️ Hindi" tab in `SECTIONS`. It shows today's lesson card, plus the test card on test days. A past day shows that day's.
5. **Test card** (only when `test` is present): an MCQ card.
   - Show one question at a time; tap an option to answer.
   - The answer turns green or red, the right answer and its one-line `explain` appear, and a "Next" button moves on.
   - At the end show the score (e.g. "8/10") with a short message.
   - Save answers and score in localStorage (key `mbaTest:<date>`) so a reload keeps progress.
   - Place it in the feed right after the lesson card on test days.
6. **AI chat:** add the 💬 AI chat button on the lesson card, like the other cards.
   - The context should be the lesson's text and sources.
   - Suggested questions: "Explain this with a hospital-sales example", "Quiz me on this", "How would I use this at work?".
7. **Version:** bump `VERSION` in `index.html`.
8. **Test it:** in a phone-sized browser (e.g. Playwright, 390×844). Check the feed, the tab, the test flow, the chat button, an archive day without `mba.json` (it must fail quietly), and the console (no errors).

Then:
- Write the first `mba.json` (S1, "Evolution of marketing") for the build date. Day 5 (S5) will be the first test day.
- Extend `tools/check.py` to validate `mba.json`:
  - date and index;
  - 5–7 lesson lines;
  - https sources;
  - on `index % 5 == 0`, a test with 10 questions, 4 options each and a valid answer index.
- Add `mba.json` to the archive step in `AGENTS.md`, and move the "MBA learning deck" section from "pending" to part of the daily build. Varun has approved these edits to `tools/check.py` and `AGENTS.md` as part of this feature.
