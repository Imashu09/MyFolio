# Md Ashraf Alam | Portfolio

A single-file animated portfolio generated with Python.

## Run it
```
pip install -r requirements.txt
python build_site.py
```
This reads `assets/` and writes `index.html`. Double-click `index.html` to preview it.
For a live server instead: `python -m http.server 8000`, then open http://localhost:8000

## Edit it
- Jobs, certificates and skills: the lists at the top of `build_site.py`.
- Photo and resume: replace the files in `assets/` (keep the names, or pass paths: `python build_site.py photo.jpg index.html resume.pdf`).
- Colours, animations, game and the runaway Exit button: the `TEMPLATE` inside `build_site.py`.

## Put it online
`index.html` is one self-contained file (photo and resume are built in).
Drag it onto https://app.netlify.com/drop, or push it to a GitHub repo named `<username>.github.io` and enable Pages.

## What's inside
- `#OPENTOWORK` photo frame; hover or click the photo for sunglasses
- Scroll-driven CSS animations, boot screen, typing roles, counters
- Resume preview and download, Hire me (drafts an email), a runaway Exit button
- Bug-squashing mini game
