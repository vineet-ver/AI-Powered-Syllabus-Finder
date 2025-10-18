import json, os, re
from functools import lru_cache
from flask import Flask, render_template, request, jsonify, abort, url_for

APP_ROOT = os.path.dirname(os.path.abspath(__file__))
DATASET_DIR = os.path.join(APP_ROOT, "dataset")

def read_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def load_all_data():
    data = {
        "exams": [],
        "schools": [],
        "colleges": []
    }
    paths = {
        "exams": os.path.join(DATASET_DIR, "exams", "exams.json"),
        "schools": os.path.join(DATASET_DIR, "schools", "course.json"),
        "colleges": os.path.join(DATASET_DIR, "colleges", "courses.json"),
    }
    for key, p in paths.items():
        if os.path.exists(p):
            data[key] = read_json(p)
    return data

def normalize_records(data):
    records = []
    def push(source, item):
        # Create a unified searchable record
        rec = {
            "source": source,  # exams|schools|colleges
            "exam_name": item.get("exam_name") or item.get("board") or item.get("program") or item.get("name"),
            "stream": item.get("stream") or item.get("discipline") or item.get("class") or "",
            "level": item.get("level", ""),
            "class": item.get("class", ""),
            "program": item.get("program", ""),
            "discipline": item.get("discipline", ""),
            "semester": item.get("semester", ""),
            "subject": item.get("subject", ""),
            "topics": item.get("topics", []),
            "official_link": item.get("official_link", ""),
            "_raw": item
        }
        # Title used in dropdowns and cards
        title_parts = [rec.get("exam_name"), rec.get("subject") or rec.get("program") or rec.get("discipline") or rec.get("class")]
        rec["title"] = " - ".join([p for p in title_parts if p])
        rec["id"] = make_id(rec)
        records.append(rec)

    for item in data.get("exams", []):
        push("exams", item)
    for item in data.get("schools", []):
        push("schools", item)
    for item in data.get("colleges", []):
        push("colleges", item)
    return records

def make_id(rec):
    key = f"{rec.get('source','')}-{rec.get('exam_name','')}-{rec.get('class','')}-{rec.get('program','')}-{rec.get('discipline','')}-{rec.get('semester','')}-{rec.get('subject','')}"
    key = re.sub(r"\\s+", "_", key.strip().lower())
    return re.sub(r"[^a-z0-9_\\-]", "", key)

@lru_cache(maxsize=1)
def get_index():
    data = load_all_data()
    records = normalize_records(data)
    # Build helpful maps
    by_id = {r["id"]: r for r in records}
    categories = {"exams": [], "schools": [], "colleges": []}
    for r in records:
        categories[r["source"]].append({"id": r["id"], "title": r["title"]})
    return {"records": records, "by_id": by_id, "categories": categories}

def simple_search(query, records, limit=25):
    q = query.strip().lower()
    if not q:
        return []
    terms = [t for t in re.split(r"\\s+", q) if t]
    scored = []
    for r in records:
        hay = " ".join([
            r.get("title",""),
            r.get("exam_name",""),
            r.get("stream",""),
            r.get("level",""),
            r.get("class",""),
            r.get("program",""),
            r.get("discipline",""),
            r.get("semester",""),
            r.get("subject",""),
            " ".join(r.get("topics", [])),
        ]).lower()
        score = sum(hay.count(t) for t in terms)
        if score:
            scored.append((score, r))
    scored.sort(key=lambda x: (-x[0], x[1]["title"]))
    return [r for _, r in scored[:limit]]

app = Flask(__name__)

@app.route("/")
def index():
    idx = get_index()
    return render_template(
        "index.html",
        exams=idx["categories"]["exams"],
        schools=idx["categories"]["schools"],
        colleges=idx["categories"]["colleges"]
    )

@app.route("/search")
def search():
    q = request.args.get("q", "")
    idx = get_index()
    results = simple_search(q, idx["records"])
    return render_template("index.html",
                           exams=idx["categories"]["exams"],
                           schools=idx["categories"]["schools"],
                           colleges=idx["categories"]["colleges"],
                           query=q,
                           results=results)

@app.route("/api/suggest")
def api_suggest():
    q = request.args.get("q", "")
    idx = get_index()
    hits = simple_search(q, idx["records"], limit=10)
    return jsonify([{"id": r["id"], "title": r["title"], "source": r["source"]} for r in hits])

@app.route("/syllabus/<rid>")
def syllabus_detail(rid):
    idx = get_index()
    rec = idx["by_id"].get(rid)
    if not rec:
        abort(404)
    return render_template("syllabus.html", rec=rec)

@app.route("/about")
def about():
    return render_template("about.html")

if __name__ == "__main__":
    print("Starting Flask app...")
    app.run(debug=True, host='127.0.0.1', port=5000)
