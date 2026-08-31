# 🎂 Preksha's 28th — Birthday Card (Python web app)

This is Preksha's birthday card wrapped in a tiny **Python (Flask)** web server so you
can put it online and share it as a **link**. Everything — photos, both videos, music —
is baked into `card.html`, so there's nothing else to upload.

```
birthday-card-app/
├── app.py            # the Flask server
├── card.html         # the birthday card (fully self-contained)
├── requirements.txt  # Python dependencies
├── Procfile          # tells hosts how to start the app
├── runtime.txt       # Python version for hosts
└── render.yaml       # one-click config for Render.com
```

---

## ▶️ Run it on your own computer (to test)

1. Install Python 3.11+ if you don't have it.
2. In a terminal, from this folder:
   ```bash
   pip install -r requirements.txt
   python app.py
   ```
3. Open **http://localhost:5000** in your browser.

That only works on *your* computer. To get a link you can send Preksha, deploy it 👇

---

## 🔗 Get a shareable link (free) — Render.com

Render runs Python apps for free and gives you a public URL like
`https://preksha-birthday-card.onrender.com`.

1. Put this folder in a **GitHub** repo (create a free GitHub account, make a new repo,
   upload these files).
2. Go to **https://render.com** → sign up (free) → **New +** → **Web Service**.
3. Connect your GitHub repo. Render reads `render.yaml` automatically, so just accept:
   - Runtime: **Python**
   - Build command: `pip install -r requirements.txt`
   - Start command: `gunicorn app:app`
   - Plan: **Free**
4. Click **Create Web Service**. In ~2 minutes you'll get a public link — **that's what you send Preksha.** 🎉

> ℹ️ On Render's free plan the app "sleeps" after 15 minutes of no visitors, so the
> *first* visit after a quiet spell can take ~30 seconds to wake up. Every visit after
> that is instant. (Paid plans stay awake, but free is fine for a birthday card.)

**Alternative Python host — PythonAnywhere:** create a free account, upload these files,
add a Flask web app pointing at `app.py`, reload. You'll get a
`yourname.pythonanywhere.com` link.

---

## ⚡ Fastest option if you DON'T need Python

Because `card.html` is completely self-contained, you don't actually need a server at all —
you can host just that one file:

- **Netlify Drop:** go to **https://app.netlify.com/drop** and drag `card.html` onto the
  page. You get a public link in seconds (rename it to `index.html` first so it opens by
  default).
- **GitHub Pages / Cloudflare Pages / Vercel:** upload `card.html` (as `index.html`) and
  publish.

The Python app is the better answer if you specifically want a Python project; the drag-drop
option is the better answer if you just want the link with zero setup.

---

## 🛠 Notes
- The card is one big HTML file (~5.5 MB) with the media embedded, so it "just works" wherever
  you host it — no separate image/video files to manage.
- Music and sound start on the first tap/click (browsers block auto-play audio); there's a
  music on/off button in the top-right corner.
- Haptics (vibration) work on supported phones (most Android/Chrome); iPhone/Safari ignore
  web vibration, but all the sounds still play.

Happy birthday, Mowgli. 🐯
