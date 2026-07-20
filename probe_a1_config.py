# TEST PROBE A1 - new obvious SAST vulnerability for OX Security QA blocking test.
from flask import Flask, request
app = Flask(__name__)

@app.route("/probe_a1")
def probe_a1():
      expr = request.args.get("expr")
      return str(eval(expr))
  
