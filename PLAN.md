# DS2002 Capstone — ACC Reality Check: Team Plan (v3)
Team: Alex, Jack, Maya, Nate | FINAL DUE: Fri Dec 18, 11:59pm ET (no extensions)

## Start here
Team repo: https://github.com/alexcho2823-del/ds2002-acc-reality-check
Before you start: download "DS2002 Capstone — ACC Reality Check.pdf" from https://github.com/jasontpv/DS2002FA26/tree/main/notebooks/08-capstone-acc and attach it to your AI chat along with this message. It has the exact wording of the 6 questions, the table definitions, the API spec, and the reflection questions.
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
- Chart title STATES THE FINDING, and any number in it is
