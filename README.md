# ✨ smiley

A tiny terminal-friendly server that sends you a smiley face and some encouragement.

Inspired by [wttr.in](https://wttr.in) — proof that the terminal can be fun.

## Try it

```bash
curl https://your-app.vercel.app
```

## Run locally

```bash
git clone https://github.com/yourusername/smiley
cd smiley
pip install vercel
vercel dev
```

Then in a new terminal tab:

```bash
curl http://localhost:3000
```

## Deploy your own

1. Fork this repo
2. Go to [vercel.com](https://vercel.com) and import your fork
3. Deploy — that's it!

## How it works

- Detects if the request is from `curl`, `wget`, or `httpie`
- If yes → sends back colorful ANSI art designed for terminals
- If no → serves a simple HTML page for browsers

Same trick used by [wttr.in](https://github.com/chubin/wttr.in)!
