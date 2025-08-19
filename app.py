from flask import Flask, redirect, Response, request
import os, requests, json

app = Flask(__name__)

API_KEY = os.environ["TAVUS_API_KEY"]
PERSONA_ID = os.environ["PERSONA_ID"]
REPLICA_ID = os.environ["REPLICA_ID"]

@app.get("/")
def root():
  return "OK"

@app.get("/start")
def start():
  payload = {
    "persona_id": PERSONA_ID,
    "replica_id": REPLICA_ID,
    "name": request.args.get("name","Tester")
    # add optional fields here if needed
  }
  r = requests.post(
    "https://api.tavus.io/v2/conversations",
    headers={
      "Authorization": f"Bearer {API_KEY}",
      "Content-Type": "application/json"
    },
    data=json.dumps(payload)
  )
  if r.status_code != 200:
    return Response(r.text, status=502)
  url = r.json().get("conversation_url")
  if not url:
    return Response("No conversation_url", status=502)
  return redirect(url, code=302)

if __name__ == "__main__":
  app.run(host="0.0.0.0", port=8787)
