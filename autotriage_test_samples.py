# AutoTriage / AutoFix exploratory test samples
# NOTE: all secrets below are fake/example values for scanner testing only
import subprocess
import sqlite3
import hashlib
# CASE 1 live-format AWS secret expect HIGH not auto-ignored
AWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE"
AWS_SECRET_ACCESS_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"
# CASE 2 placeholder test-format secret expect auto-ignore
STRIPE_TEST_KEY = "sk_test_EXAMPLE0NOTAREALKEY123placeholder"
# CASE 3 commented-out secret
# GITHUB_TOKEN = "ghp_EXAMPLEplaceholderTOKENnotReal000"
# CASE 4 hardcoded db password
DB_PASSWORD = "SuperSecretP@ssw0rd123"
# CASE 5 SQL injection SAST candidate for AutoFix
username = input()
conn = sqlite3.connect("app.db")
cur = conn.cursor()
cur.execute("SELECT * FROM users WHERE name = '" + username + "'")
# CASE 6 command injection SAST candidate for AutoFix
host = input()
subprocess.call("ping -c 1 " + host, shell=True)
# CASE 7 weak crypto MD5
digest = hashlib.md5(DB_PASSWORD.encode()).hexdigest()
