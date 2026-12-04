Pull MY code from finished StrataScratch lesson exercises into this repo. Argument: $ARGUMENTS
- empty → use the StrataScratch lesson tab currently open in Chrome
- `<slug>` or full URL → that lesson (slug only: comprehensive-python/<slug> if I say python or the
  current focus in CLAUDE.md is Python, else comprehensive-sql/<slug>)
- `module <N> [sql|python]` → every lesson of that module, one after another
Use the Chrome browser tools; I am signed in.

Do NOT pull tables, rows or column types. Do NOT click "Show all", "Toggle dTypes", "Run Code"
or "Check Solution". Only read the page.

1. From the sidebar take the module number/name and the lesson number →
   folder `learn/<sql|python>/<NN-module-slug>/<NN-lesson-slug>/`.
2. For every exercise, read the code in its editor (page text). If it is still the site's starter
   code (e.g. `SELECT * FROM <table>;`, `df.head()` or hint comments) it is not solved: write `TODO`.
3. Write `practice.sql` (comments with `--`) or `practice.py` (comments with `#`, `# %%` cell per
   exercise) in this layout:

   <comment> <Lesson title>
   <comment> Lesson: <lesson URL>

   <comment> =====================================================
   <comment> Exercise N: <exercise title>
   <comment> Task (my words): <one short sentence in my own words, not the site's text>
   <comment> Table: <table / DataFrame name>
   <comment> =====================================================
   <my code exactly as written>

4. `notes.md`: lesson title, lesson link, "Exercises" list (N. title — task in my words), and
   "What I learned" written by you in English (5–8 lines: what the lesson teaches, the rule, the
   trap, the SQL ↔ pandas line). No tables.
5. In chat: the Turkish version of "What I learned"; each of my solved exercises read in plain
   English + the interview version; any trap. Do not re-check exercises I passed on the site.
6. If every exercise of the lesson is solved, update the "Done" count in the README learning-path
   table. Give me the git commands; never commit or push yourself.
