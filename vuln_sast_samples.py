# SAST test samples - flat module level, textbook vulnerable sinks
import subprocess
import sqlite3
import os
import yaml
import ast
user_input = input()
# CASE A command injection subprocess shell=True with concatenation
subprocess.Popen("ping -c 1 " + user_input, shell=True)
# CASE B os.system command injection
os.system("echo " + user_input)
# CASE C SQL injection string concatenation
conn = sqlite3.connect("app.db")
cur = conn.cursor()
cur.execute("SELECT * FROM users WHERE name = '" + user_input + "'")
# CASE D unsafe eval RCE
result = ast.literal_eval(user_input)
# CASE E unsafe yaml load RCE
data = yaml.load(user_input)
