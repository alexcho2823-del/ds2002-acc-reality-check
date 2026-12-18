import sqlite3 
import os 
from fastapi import FastAPI, HTTPException
from datetime import date as calendar_date

DB_PATH = os.path.join(os.path.dirname(__file__), "acc.db")
app = FastAPI(title = "ACC Reality Check")

def query(sql, params = ()):
    with sqlite3.connect(DB_PATH) as conn:
        conn.row_factory = sqlite3.Row
        return [dict(r) for r in conn.execute(sql, params).fetchall()]

@app.get('/teams')
def list_teams(): 
    rows = query(""" 
    SELECT
        team.team_id AS teamId,
        team.torvik_name AS team,
        COALESCE(SUM(teamGame.margin > 0), 0) AS wins,
        COALESCE(SUM(teamGame.margin < 0), 0) AS losses,
        ROUND(teamRating.adjoe - teamRating.adjde, 2) AS efficiencyMargin,
        AVG(opponentRating.barthag) AS averageOpponentBarthag
        FROM teams team
        LEFT JOIN team_games teamGame
            ON teamGame.team_id = team.team_id
        LEFT JOIN teams opponent
            ON opponent.team_id = teamGame.opp_id
        LEFT JOIN ratings teamRating
            ON teamRating.torvik_name = team.torvik_name
            AND teamRating.snapshot_date = (SELECT MAX(snapshot_date) FROM ratings)
        LEFT JOIN ratings opponentRating
            ON opponentRating.torvik_name = opponent.torvik_name
            AND opponentRating.snapshot_date = (SELECT MAX(snapshot_date) FROM ratings)
        WHERE team.is_acc = 1
        GROUP BY team.team_id""") 
    for team in rows:
        if team["wins"] + team["losses"] == 0: 
            team["label"] = "Played no games"
        else:
            if team["losses"] == 0:
                teamRecord = "Undefeated" 
            else:
                teamRecord = "Not undefeated" 
            if team["averageOpponentBarthag"] is None:
                opponentRecord = "No opponents have been rated"
            elif team["averageOpponentBarthag"] < 0.5:
                opponentRecord = "Weaker opponents"
            else:
                opponentRecord = "Stronger opponents"
            team["label"] = teamRecord + ", " + opponentRecord 
        if team["averageOpponentBarthag"] is not None: 
            team["averageOpponentBarthag"] = round(team["averageOpponentBarthag"], 2)
    return rows

@app.get('/teams/{team}') 
def one_team(team: str):
    teamSummary = None
    team = team.strip()
    for row in list_teams(): 
        if row["team"].lower() == team.lower():
            teamSummary = row 
            break 
    if teamSummary is None:
        raise HTTPException(status_code = 404, detail = f"ACC Team: {team} not found") 
    previousGames = query(""" 
    SELECT
        game.game_date_et AS date, 
        opponent.espn_name AS opponent, 
        teamGame.margin
    FROM team_games teamGame
    JOIN games game
        ON game.game_id = teamGame.game_id 
    JOIN teams opponent 
        ON opponent.team_id = teamGame.opp_id
    WHERE teamGame.team_id = ?
    ORDER BY game.game_date_et DESC
    LIMIT 5""", (teamSummary["teamId"],)) 
    return {"teamSummary": teamSummary, "previousFiveGames": previousGames} 

@app.get('/games') 
def games_on_et_date(date: str):
    date = date.strip()
    try:
        if calendar_date.fromisoformat(date).isoformat() != date:
            raise ValueError 
    except ValueError:
        raise HTTPException(status_code = 400, detail = "Invalid date provided, must be formatted YYYY-MM-DD") 
    return query("""
    SELECT
        game.game_date_et AS date,
        homeTeam.espn_name AS homeTeam,
        awayTeam.espn_name AS awayTeam,
        game.home_pts AS homePoints,
        game.away_pts AS awayPoints
    FROM games game
    JOIN teams homeTeam
        ON homeTeam.team_id = game.home_id
    JOIN teams awayTeam
        ON awayTeam.team_id = game.away_id
    WHERE game.game_date_et = ?""", (date,)) 

@app.get('/matchup') 
def team_comparison(a: str, b: str):
    teamRatings = []
    a = a.strip()
    b = b.strip()
    for teamName in (a, b):
        rows = query("""
        SELECT
            team.torvik_name AS team,
            ROUND(teamRating.adjoe, 2) AS adjoe,
            ROUND(teamRating.adjde, 2) AS adjde,
            teamRating.barthag AS barthag,
            ROUND(teamRating.adjoe - teamRating.adjde, 2) AS efficiencyMargin
        FROM teams team
        JOIN ratings teamRating
            ON teamRating.torvik_name = team.torvik_name
        WHERE lower(team.torvik_name) = lower(?)
            AND teamRating.snapshot_date = (SELECT MAX(snapshot_date) FROM ratings)""", (teamName,)) 
        if not rows: 
            raise HTTPException(status_code = 404, detail = f"Team: {teamName} rating not found") 
        teamRatings.append(rows[0])
    teamOneRatings, teamTwoRatings = teamRatings 
    if teamOneRatings["barthag"] > teamTwoRatings["barthag"]:
        favoriteTeam = teamOneRatings["team"] 
    elif teamTwoRatings["barthag"] > teamOneRatings["barthag"]:
        favoriteTeam = teamTwoRatings["team"] 
    else:
        favoriteTeam = None
    teamOneRatings["barthag"] = round(teamOneRatings["barthag"], 2) 
    teamTwoRatings["barthag"] = round(teamTwoRatings["barthag"], 2)
    return {"teamOne": teamOneRatings, "teamTwo": teamTwoRatings, "favoriteTeam": favoriteTeam, "efficiencyMarginGap": round((teamOneRatings["efficiencyMargin"] - teamTwoRatings["efficiencyMargin"]), 2)}

@app.get('/leaders')
def ranked_players(stat: str): 
    stat = stat.strip().lower()
    cols = {"points": "pts", "rebounds": "reb", "assists": "ast", "steals": "stl", "blocks": "blk"} 
    if stat not in cols:
        raise HTTPException(status_code = 400, detail = "Points, rebounds, assists, steals, or blocks must be included")
    playerInfo = cols[stat]
    return query(f"""
    SELECT
        playerGame.player_name AS player,
        team.torvik_name AS team,
        ROUND(AVG(playerGame.{playerInfo}), 2) AS statsPerGame
    FROM player_games playerGame
    JOIN teams team
        ON team.team_id = playerGame.team_id
    WHERE team.is_acc = 1
    GROUP BY playerGame.player_id, playerGame.team_id
    ORDER BY AVG(playerGame.{playerInfo}) DESC""")