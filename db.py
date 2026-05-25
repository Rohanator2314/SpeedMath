import sqlite3
import time
import os

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "leaderboard.db")

LEADERBOARD_TABLES = {
    1: "SpeedMathLeaderboard",
    2: "AlgebraLeaderboard",
    3: "GeometryLeaderboard",
    4: "GuessLeaderboard",
}

_conf = None


def get_conf():
    global _conf
    if _conf is not None:
        return _conf
    try:
        file = open("config.txt", "r")
        _conf = eval(file.read())
        return _conf
    except Exception:
        print("Error Getting Config Data")
        return {}


def _get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA journal_mode=WAL")
    return conn


def add_db(leaderboard_data, leaderboard_type):
    """Add a score to the local leaderboard and print the current standings.

    leaderboard_data: (name, score) tuple
    leaderboard_type: int (1=SpeedMath, 2=Algebra, 3=Geometry, 4=Guess)
    """
    table = LEADERBOARD_TABLES.get(leaderboard_type)
    if table is None:
        print("Unknown leaderboard type")
        return

    name, score = leaderboard_data
    conf = get_conf()
    dif = conf.get("DIFFICULTY", 2)

    table_name = f"{table}{dif}"

    conn = _get_connection()
    cursor = conn.cursor()

    cursor.execute(
        f"CREATE TABLE IF NOT EXISTS [{table_name}] (Player TEXT, Score REAL)"
    )

    # For number guess (type 4), higher score is better; for others, lower time is better
    if leaderboard_type == 4:
        cursor.execute(
            f"DELETE FROM [{table_name}] WHERE Player=? AND Score<?",
            (name, score),
        )
        order = "DESC"
    else:
        cursor.execute(
            f"DELETE FROM [{table_name}] WHERE Player=? AND Score>?",
            (name, score),
        )
        order = "ASC"

    cursor.execute(
        f"INSERT INTO [{table_name}] (Player, Score) VALUES (?, ?)",
        (name, score),
    )
    conn.commit()

    print(f"\nCurrent leaderboard for {table_name}:\n")
    cursor.execute(f"SELECT Player, Score FROM [{table_name}] ORDER BY Score {order}")
    results = cursor.fetchall()

    print("Placing | Name | Score")
    for i, (player, sc) in enumerate(results, 1):
        print(f"{i}. {player} - {sc}")

    conn.close()


def db_connect():
    pass


def give_connect():
    return None
