#!/usr/bin/env python3
"""Score an Upwork proposal for the things that get it opened: exact deliverable,
price, timeline, a question, and no spam/guarantee language."""
import argparse, json, re, sys
SPAM=["guarantee","100% ranking","dear sir","i am expert in all","please hire me","lowest price","asap sir"]
def score(text):
    t=text.strip(); low=t.lower(); first=t.split("\n")[0]
    checks={
      "price_in_first_line": bool(re.search(r"\$\s?\d",first)),
      "timeline_in_first_line": bool(re.search(r"\b(hour|hours|day|days|week|24h)\b",first.lower())),
      "deliverable_first_line": len(first.split())>=6,
      "asks_question": "?" in t,
      "short_enough": 40 <= len(t.split()) <= 220,
      "no_spam_language": not any(s in low for s in SPAM),
      "no_offplatform_contact": not re.search(r"(@gmail|whatsapp|telegram|skype)",low),
    }
    points=sum(checks.values()); total=len(checks)
    fixes=[k.replace("_"," ") for k,v in checks.items() if not v]
    return {"score":round(points/total*100),"checks":checks,"fix":fixes}
if __name__=="__main__":
    ap=argparse.ArgumentParser(); ap.add_argument("file",nargs="?"); a=ap.parse_args()
    text=open(a.file).read() if a.file else sys.stdin.read()
    print(json.dumps(score(text),indent=2))
