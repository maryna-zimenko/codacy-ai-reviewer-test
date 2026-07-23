# F2: under-generation probe - 4 distinct issues in different lines
import os
import sqlite3
user_input = input()
os.system("echo " + user_input)
value = eval(user_input)
conn = sqlite3.connect("app.db")
conn.cursor().execute("SELECT * FROM t WHERE n = " + user_input)
import subprocess
subprocess.Popen(user_input, shell=True)
