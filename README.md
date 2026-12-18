# DS2002 Capstone: ACC Reality Check

**Question:** Which ACC men's basketball teams are as good as their records, and which ones built their records on easy opponents?

We combine Bart Torvik's team ratings with ESPN game results and box scores, store everything in a SQLite database (`acc.db`), answer six questions with SQL, and publish the results as a FastAPI service.

## Team

Alex Cho, Jack Lenk, Maya Dias, Nate Carter

## Links

- **Final notebook:** [`ACC_Reality_Check.ipynb`](ACC_Reality_Check.ipynb)
- **Live API:** https://teamwallyworld.pythonanywhere.com (interactive docs at [/docs](https://teamwallyworld.pythonanywhere.com/docs))
- **Presentation video (8 minutes or less):** https://drive.google.com/file/d/1749sYy2fQGs5QILnVKOygGvw-GKytSbZ/view?usp=sharing
- **Slides:** https://docs.google.com/presentation/d/1koqYXHkJagGpkvUz0PvnxiMSbyDE67psUzyHbyMJtOY/edit?usp=sharing

## Data sources

| Source | URL | Date pulled |
|---|---|---|
| ESPN scoreboard (one request per date, ACC games only) | `https://site.api.espn.com/apis/site/v2/sports/basketball/mens-college-basketball/scoreboard?groups=2&dates=YYYYMMDD&limit=200` | Games from Nov 1 to Dec 15, 2026; final pull Dec 16, 2026 |
| ESPN game summary (one request per finished game, for box scores) | `https://site.api.espn.com/apis/site/v2/sports/basketball/mens-college-basketball/summary?event=GAME_ID` | Dec 16, 2026 |
| Torvik ratings (Time Machine daily archive, one snapshot per day) | `https://barttorvik.com/timemachine/bundles/2027_team_results_daily.zip` | Downloaded Dec 16, 2026; snapshots cover Nov 1 to Dec 15 |

Torvik blocks scripted requests, so the archive was downloaded in a browser and saved to `data/raw/torvik/`. Every ESPN response is saved to `data/raw/espn/`. All analysis uses games through **Dec 15, 2026** (Eastern date).

## How to run the notebook

1. Open `ACC_Reality_Check.ipynb` in Jupyter or Colab.
2. Choose **Restart kernel and run all cells**.

The first cell clones this repository if the `data/raw` folder is not found (for example, in Colab). The pipeline reads the saved raw files, so it makes no requests to ESPN or Torvik. Each run deletes and rebuilds `acc.db` from scratch, and the load step prints the row counts after two consecutive loads to show they match. The one cell that needs internet is chart 4, which calls the live API.

Packages: `pandas`, `matplotlib`, `requests`, `adjustText` (chart 1 installs it if it is missing), plus Python's built-in `sqlite3`.

## Database tables (`acc.db`)

Ratings are stored for all Division I teams, not only the ACC, because opponents need ratings too. The `ratings` table has one row per team per day, so queries filter on `snapshot_date`.

| Table | One row per | Primary key |
|---|---|---|
| `teams` | team (ESPN id, ESPN name, Torvik name, ACC flag) | `team_id` |
| `team_crosswalk` | source spelling of a team name | `source`, `source_name` |
| `ratings` | team per snapshot date | `torvik_name`, `snapshot_date` |
| `games` | finished game, with the Eastern date | `game_id` |
| `team_games` | team per game (points, margin, box score totals, estimated possessions) | `game_id`, `team_id` |
| `player_games` | player per game | `game_id`, `player_id` |

## API

Live at https://teamwallyworld.pythonanywhere.com/. The code is in `api/main.py` and the packages it needs are in `api/requirements.txt`. The API reads only `acc.db`, and every query uses `?` placeholders for request values.

| Route | Returns |
|---|---|
| `GET /teams` | The 18 ACC teams: record, efficiency margin, average opponent Barthag, and a short label |
| `GET /teams/{team}` | One team's summary and its last five games (unknown team returns 404) |
| `GET /games?date=YYYY-MM-DD` | Games on that Eastern date with both teams and the score (bad date returns 400) |
| `GET /matchup?a=&b=` | Both teams' ratings, the favorite (higher Barthag), and the efficiency-margin gap (unknown team returns 404) |
| `GET /leaders?stat=` | ACC per-game leaders in points, rebounds, assists, steals, or blocks (any other stat returns 400) |

## Key findings

- **Record vs. rating (Q1):** Win percentage and efficiency margin correlate at only 0.51. Pittsburgh (11-1) rates 12th in the ACC, while Louisville (7-4) rates 4th.
- **Schedule strength (Q2):** Louisville has played the toughest schedule (average opponent Barthag 0.727) and Syracuse the easiest (0.422). Our ranking closely matches Torvik's `sos` (Spearman 0.98).
- **Raw vs. adjusted efficiency (Q4):** Teams with weak schedules look better raw than adjusted (Wake Forest +22.7 raw vs. +14.1 adjusted). Louisville is the reverse (+10.9 raw vs. +23.6 adjusted).
- **Does the rating predict the winner? (Q6):** The team with the higher pre-game Barthag won 172 of 208 games tested (82.7%).

Full answers to all six questions, with the SQL and charts, are in section 4 of the notebook.

## Reflection

The answers to the five reflection questions are in **section 7 of `ACC_Reality_Check.ipynb`**.

## Repository layout

```
ACC_Reality_Check.ipynb   final notebook (pipeline, SQL, charts, decision log, reflection)
acc.db                    the SQLite database the answers and the API came from
api/main.py               FastAPI application
api/requirements.txt      packages the API needs
data/raw/espn/            saved ESPN scoreboard and summary responses
data/raw/torvik/          saved Torvik archive and browser downloads
```
