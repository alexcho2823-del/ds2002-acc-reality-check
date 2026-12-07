# 👋 READ THIS FIRST 

1. **Accept the GitHub invite.** Check your email or github.com/notifications for the invite to alexcho2823-del/ds2002-acc-reality-check. You can't push until you accept.
2. **Download the brief.** Get "DS2002 Capstone — ACC Reality Check.pdf" from https://github.com/jasontpv/DS2002FA26/tree/main/notebooks/08-capstone-acc (click the file → download button).
3. **Find your section** below (JACK / MAYA / NATE / ALEX) and work through the checklist in order.
4. **Where to work:** only in work/<yourname>.ipynb, never in ACC_Reality_Check.ipynb. Alex merges everything at the end.
5. **When to start:**
   - Jack: now. Today's Torvik snapshot (Dec 7) is already in the repo; start daily downloads tomorrow (Dec 8).
   - Maya + Nate: read the brief + Appendix A now; your queries start when the partial acc.db is pushed (~Wed Dec 9 / Thu Dec 10).

---

# DS2002 Capstone — ACC Reality Check: Team Plan (v3)
Team: Alex, Jack, Maya, Nate | FINAL DUE: Fri Dec 18, 11:59pm ET (no extensions)

## Start here
Team repo: https://github.com/alexcho2823-del/ds2002-acc-reality-check
Full brief (attach to your AI chat): "DS2002 Capstone — ACC Reality Check.pdf" at https://github.com/jasontpv/DS2002FA26/tree/main/notebooks/08-capstone-acc. It has the exact wording of the 6 questions, the table definitions, the API spec, and the reflection questions.
Grading rubric: https://github.com/jasontpv/DS2002FA26/blob/main/rubrics/PROJECT_RUBRIC.md
Capstone overview and dates: https://github.com/jasontpv/DS2002FA26/tree/main/notebooks/08-capstone-acc (the README on that page summarizes the project and schedule)
Questions or blockers → post in the group chat right away.

## Context
Question: Which ACC men's basketball teams are as good as their records, and which built records on easy opponents?
Pipeline: Torvik ratings CSV + ESPN JSON → clean/reshape (pandas) → SQLite acc.db (6 tables) → answer 6 questions with SQL → FastAPI on PythonAnywhere → 4 charts → README + reflection + ≤8 min video where everyone speaks.
Brief sections: 5 = tables, 6 = the 6 questions, 7 = charts, 8 = API, 9 = what to turn in, 10 = grading, 11 = reflection, Appendix A = basketball terms.
Torvik CSV: https://barttorvik.com/2027_team_results.csv (Torvik blocks code/Colab, so per the professor: download it in your browser and load the saved file).
ESPN scoreboard: https://site.api.espn.com/apis/site/v2/sports/basketball/mens-college-basketball/scoreboard?groups=2&dates=YYYYMMDD&limit=200
ESPN summary: https://site.api.espn.com/apis/site/v2/sports/basketball/mens-college-basketball/summary?event=GAME_ID

## How the work flows
Alex + Jack build the pipeline + database + API first (they're starting now).
Maya + Nate write the SQL answers, charts and write-ups once acc.db is pushed (~Dec 9–10).
Alex will push a PARTIAL acc.db early so you can write queries against it; they'll still work on the full version.

## Who owns what
| Person | Owns |
|---|---|
| Alex | Repo, ESPN pulls, games/team_games/player_games, name crosswalk, teams table, acc.db schema + load, decision log, final notebook, submission |
| Jack | FastAPI (5 routes) + PythonAnywhere; daily Torvik snapshots; ratings table |
| Maya | Q1, Q2, Q4 (SQL + written answers); charts 1 & 2; README |
| Nate | Q3, Q5, Q6 (SQL + written answers); chart 3; chart 4 (from Jack's live API); organizes the video |

Reflection (one solid paragraph each, section 11 of the brief): Alex → "The crosswalk" + "A pipeline decision"; Jack → "Trust"; Maya → "Your numbers and Torvik's"; Nate → compiles "Teamwork" (everyone sends Nate 2–3 sentences about what they did and what they'd change with another week).
Everyone commits their own code to the repo and speaks in the video about their part.

## Database tables (exact names; [brackets] = primary key)
- teams: [team_id] (ESPN id), espn_name, torvik_name (null if no rating), is_acc (0/1)
- team_crosswalk: [source, source_name], team_id
- ratings: [torvik_name, snapshot_date], conf, record, adjoe, adjde, barthag, adjt, sos, ncsos, wab   (all ~365 D-I teams)
- games: [game_id], game_date_et (YYYY-MM-DD Eastern), start_utc, home_id, away_id, home_pts, away_pts, neutral (0/1)
- team_games: [game_id, team_id], opp_id, site ('H','A','N'), pts_for, pts_against, margin, fgm, fga, fg3m, fg3a, ftm, fta, oreb, dreb, reb, ast, stl, blk, tov, poss
- player_games: [game_id, player_id], team_id, player_name, minutes, pts, reb, ast, stl, blk, tov

Join ratings to games via teams.torvik_name. Efficiency margin = adjoe − adjde.
Possessions = FGA − OREB + TO + 0.475×FTA, per team, averaged across both teams in the game.
Need a new column? Ask in the group chat before adding it.

## Repo layout
data/raw/torvik/torvik_YYYY-MM-DD.csv · data/raw/espn/ · acc.db · ACC_Reality_Check.ipynb (final, from starter template) · work/<yourname>.ipynb (draft your part here) · api/main.py + api/requirements.txt

Work ONLY in your own work/<yourname>.ipynb, never directly in ACC_Reality_Check.ipynb, so nobody overwrites anyone. Alex merges.

To use acc.db in Colab: clone the team repo (or upload acc.db from it), then:

    import sqlite3, pandas as pd
    con = sqlite3.connect("acc.db")
    pd.read_sql("SELECT ...", con)

Colab deletes files when the session ends, so commit/push often.

## Timeline
- Mon Dec 7: First Torvik snapshot is in the repo (Alex). Repo created.
- Tue Dec 8: Jack starts daily Torvik downloads (EVERY day through Dec 18) and sends load_ratings() to Alex.
- Wed Dec 9: Alex pushes partial acc.db. Jack has the API running on PythonAnywhere.
- Before Dec 10 (Maya + Nate): read the brief + Appendix A, set up Colab, clone the repo, open the partial acc.db.
- Thu Dec 10: full acc.db pushed. Maya + Nate start queries.
- Sat Dec 12: API live on the real db; Jack posts the URL + example calls.
- Mon Dec 14: all 6 answers + charts 1–3 done.
- Tue Dec 15: chart 4 done. Reflection paragraphs to the group.
- Wed Dec 16: README done. Alex pushes the final acc.db; Jack re-uploads it.
- Thu Dec 17: record the video (~2 min each).
- Fri Dec 18: someone who didn't edit the notebook restarts it and runs everything top to bottom; Alex submits by 8pm.

## Rules for every answer, chart, and API route
- The answer comes from a SQL query run against acc.db (pandas only for drawing the chart).
- Written in full sentences, naming the numbers AND how many games they're based on.
- Chart title STATES THE FINDING, and any number in it is computed from the query result (not typed). Both axes labeled with units.
- "ACC teams" = teams WHERE is_acc = 1 (18 teams).
- "Newest snapshot" = MAX(snapshot_date) in ratings.
- Unrated opponents (non-D-I, torvik_name IS NULL): count them in records and margins, leave them out of any Barthag average, and report how many there were.
- Points per 100 possessions = 100 * SUM(pts_for) / SUM(poss) (sum first, then divide; don't average per-game rates).
- Jack's /teams computes average opponent Barthag the same way as Maya's Q2, so the API and the notebook agree.

---

## JACK — API + Torvik snapshots
- [ ] Starting Tue Dec 8, every day through Dec 18: download the Torvik CSV in a browser, rename it torvik_YYYY-MM-DD.csv, upload it to data/raw/torvik/ in the repo. (Q6 needs the ratings from before each game; a missed day can't be filled in later.) If you can't do it one day, tell the group so someone else does.
- [ ] load_ratings(): read every file in that folder, take snapshot_date from the file name, keep the contract columns (CSV has two "rank" columns; pandas names the 2nd rank.1). Send it to Alex by Tue Dec 8.
- [ ] api/main.py reading only acc.db; requirements.txt. Until the partial db exists, build a tiny fake acc.db with the same schema to develop against.
- [ ] /teams: 18 ACC teams with record, efficiency margin (newest snapshot), avg opponent Barthag, short label (agree on the rules with Alex, e.g. "unbeaten, weak schedule").
- [ ] /teams/{team}: summary + last 5 games (opponent, margin); unknown → 404.
- [ ] /games?date=YYYY-MM-DD: games on that Eastern date with both teams + scores; bad date → 400.
- [ ] /matchup?a=&b=: both teams' ratings, the favorite (higher Barthag), the efficiency-margin gap; unknown team → 404.
- [ ] /leaders?stat=: per-game leaders for points/rebounds/assists/steals/blocks only, else 400 (map stat → column with a dict; never f-string user input into SQL).
- [ ] ? placeholders in every query. /docs lists all 5 routes.
- [ ] After every upload: ls -lh on acc.db (0 bytes = "no such table" everywhere), then reload the web app.
- [ ] Post the live URL + example calls by Dec 12. Re-upload the final acc.db Dec 16.
- [ ] Reflection: "Trust" — if the pipeline ran every morning for the rest of the season, what breaks first and how would you find out?

## MAYA — Q1, Q2, Q4 + charts 1 & 2 + README
- [ ] Before Dec 10: read the brief (section 6 + Appendix A), set up Colab, clone the repo, open the partial acc.db.
- [ ] Q1 record vs rating: win % from games vs efficiency margin from the newest snapshot, for the 18 ACC teams. Which teams' records look better than their play, and vice versa? If a team's game count differs from Torvik's record column, find out why and explain it.
- [ ] Q2 opponents' strength: average opponent Barthag per ACC team (joins team_games + teams + ratings, newest snapshot), number of unrated opponents per team, rank the teams, compare with Torvik's sos column and describe where they disagree.
- [ ] Q4 pace + efficiency: possessions per game, points scored/allowed per 100 possessions from team_games; compare with adjoe/adjde and explain the gaps (teams with weak opponents usually look better raw than adjusted).
- [ ] Chart 1: win % vs efficiency margin, all 18 teams labeled. Chart 2: avg opponent Barthag per team, sorted.
- [ ] README: team members, both source URLs + pull dates, how to run, list of tables, API URL + routes, where the reflection is, video link.
- [ ] Reflection: "Your numbers and Torvik's" (Q4 is a natural example).

## NATE — Q3, Q5, Q6 + charts 3 & 4 + video
- [ ] Before Dec 10: read the brief (section 6 + Appendix A), set up Colab, clone the repo, open the partial acc.db.
- [ ] Q3 close games + form: close wins/losses (margin ≤ 5) per ACC team, plus a rolling 5-game average margin using a window function: AVG(margin) OVER (PARTITION BY team_id ORDER BY game_date_et ROWS BETWEEN 4 PRECEDING AND CURRENT ROW). Which records depend on close wins? Who's trending up/down?
- [ ] Q5 who carries each team: each ACC team's leading scorer and their share of team points; which teams depend most on one player. (Optional: extend to rebounds/steals/blocks.)
- [ ] Q6 does the rating predict the winner: for each game after the first snapshot, use the latest snapshot dated BEFORE the game; favorite = higher Barthag; report the favorite's win % and the number of games tested. Note: our first saved snapshot is Dec 7, so Q6 will cover only a small number of games. That's expected; state the count clearly. (Alex is confirming with the professor.)
- [ ] Chart 3: rolling 5-game margin for at least 4 teams (small multiples or clearly separate lines).
- [ ] Chart 4: call Jack's LIVE API with requests (not the db), turn the JSON into a DataFrame, chart any result.
- [ ] Organize the video: ≤ 8 min, everyone speaks; covers the question, the pipeline + one decision we can defend, the findings with numbers, a live API call, one thing that broke. Upload as unlisted YouTube / UVA Box / Drive and test the link in a private window.
- [ ] Collect everyone's "Teamwork" sentences into one reflection answer.

## ALEX — Pipeline + database + final assembly
- [ ] Repo + layout + starter template copied in; add everyone as collaborators.
- [ ] Ask the professor on Discord about Q6 with limited snapshots (and the "Game Day Pulse" Canvas title).
- [ ] ESPN scoreboards Nov 1 → yesterday, cached to disk; summaries for finished games; UTC → Eastern dates; neutral-site flag; games, team_games (2 rows/game + possessions), player_games.
- [ ] Crosswalk with unmatched names printed before/after the fixes; asserts: 18 ACC teams matched, no duplicate Torvik matches.
- [ ] Schema + INSERT OR REPLACE load; show row counts are unchanged after a second run.
- [ ] Push partial acc.db by Dec 9, full by Dec 10, final Dec 16.
- [ ] Decision log with rows affected. Merge everyone's work into the final notebook.
- [ ] Reflection: "The crosswalk" + "A pipeline decision". Final run + submit the repo URL, API URL, and video link on Canvas.
