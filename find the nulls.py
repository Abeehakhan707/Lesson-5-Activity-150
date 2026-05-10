import sqlite3
import pandas as pd

database = "database.sqlite"
conn = sqlite3.connect(database)

print("Connected to database successfully")

tables = pd.read_sql_query("""
SELECT * 
FROM sqlite_master 
WHERE type='table';
""", conn)

print(tables)

player = pd.read_sql_query("""
SELECT * 
FROM Player;
""", conn)

print(player)

team = pd.read_sql_query("""
SELECT * 
FROM Team;
""", conn)

print(team)

null_values = pd.read_sql_query("""
SELECT * 
FROM Player
WHERE Player_Name IS NULL;
""", conn)

print(null_values)

max_points = pd.read_sql_query("""
SELECT MAX(Points) AS Highest_Points
FROM Team;
""", conn)

print(max_points)

min_points = pd.read_sql_query("""
SELECT MIN(Points) AS Lowest_Points
FROM Team;
""", conn)

print(min_points)

avg_points = pd.read_sql_query("""
SELECT AVG(Points) AS Average_Points
FROM Team;
""", conn)

print(avg_points)

total_players = pd.read_sql_query("""
SELECT COUNT(*) AS Total_Players
FROM Player;
""", conn)

print(total_players)

sorted_teams = pd.read_sql_query("""
SELECT * 
FROM Team
ORDER BY Points DESC;
""", conn)

print(sorted_teams)

high_scorers = pd.read_sql_query("""
SELECT * 
FROM Player
WHERE Points > 20;
""", conn)

print(high_scorers)

group_teams = pd.read_sql_query("""
SELECT City, COUNT(*) AS Total_Teams
FROM Team
GROUP BY City;
""", conn)

print(group_teams)

conn.close()

print("Database connection closed")