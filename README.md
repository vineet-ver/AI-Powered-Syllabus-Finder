# AI-Powered Syllabus Finder

A fast, Flask-only web app to search and browse syllabuses for Exams, Schools, and Colleges from curated JSON datasets with a modern glassmorphism UI.

## Highlights
- Instant search with dropdown navigation across Exams, CBSE/boards, and College programs.
- Pure Flask + Python, no DB required; reads structured JSON files.
- Elegant dark, glassy theme with responsive layout and sticky footer.

## Demo
- Home: unified search bar, three pickers (Exams | Schools | Colleges).   
- Detail: subject-wise topics with official source link if present.

## Project structure
```
ai_syllabus_finder/
├── app.py
├── static/
│   └── style.css
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── syllabus.html
│   └── about.html
├── dataset/
│   ├── exams/
│   │   └── exams.json
│   ├── schools/
│   │   └── course.json
│   └── colleges/
│       └── courses.json
└── requirements.txt
```


## Requirements
- Python 3.9+ and pip/venv.
- Install packages listed in requirements.txt.

## Quick start
- Create venv, install, run:
  - Windows (PowerShell)
    - python -m venv .venv
    - .\.venv\Scripts\Activate.ps1
    - python -m pip install -r requirements.txt
    - python app.py
  - macOS/Linux
    - python3 -m venv .venv
    - source .venv/bin/activate
    - python -m pip install -r requirements.txt
    - python app.py

- Alternatively via Flask CLI:
  - Windows PowerShell
    - $Env:FLASK_APP="app.py"; flask run
  - macOS/Linux
    - export FLASK_APP=app.py; flask run

## Dataset format
- exams.json: array of exam records with keys like exam_name, stream, level, subject, topics[], official_link.[1]
- course.json (schools): CBSE/board records with class, subject, topics, official_link.
- courses.json (colleges): program, discipline, semester, subject, credits, topics, official_link.

Example entry
```json
{
  "exam_name": "UPSC Civil Services (CSE) Prelims",
  "stream": "Administration",
  "level": "National",
  "subject": "General Studies Paper I",
  "topics": ["Polity", "Economy", "History", "Geography", "Environment", "Sci-Tech", "CA"],
  "official_link": "https://upsc.gov.in/examinations/revised-syllabus-scheme"
}
```


## Features
- Search: keyword search across titles, subjects, topics.
- Dropdowns: quick navigation per category, deep-links to details.
- Sticky footer + responsive design with glassmorphism theme.

## Customization
- Styling: edit static/style.css for theme colors, blur, and glow.
- Data: update files in dataset/ and restart the server; no migrations needed.[1]
- Routes/APIs:
  - GET / → home with search and pickers.
  - GET /search?q=... → results on home.
  - GET /syllabus/<id> → syllabus details page.
  - GET /api/suggest?q=... → JSON autosuggest.

## Troubleshooting
- ModuleNotFoundError: flask → install in active venv: python -m pip install Flask.[6]
- “Could not locate a Flask application” → set FLASK_APP=app.py or run python app.py.[7]
- Port 5000 in use → flask run -p 5001 or app.run(port=5001).

## Roadmap
- Add fuzzy search and highlighting.
- Source validators and versioning for yearly syllabus updates.
- Export: PDF/CSV of selected syllabus.

## License
- MIT or your preferred OSS license; please check original syllabus sources’ terms when redistributing content.

## Developer
- Built by Vineet.
