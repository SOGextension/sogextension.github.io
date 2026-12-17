# SOG Ask: the short-answer server

A tiny Cloudflare Worker. It receives a question from SOG's Search tab, asks
Claude Haiku 5.5 for a 1–5 word answer and up to 10 verse references, and
returns `{answer, refs}`. It never returns verse text: the app shows every
verse from its own files and drops any reference that does not exist.

- Only `https://sogextension.github.io` may call it (change with `ALLOWED_ORIGINS`).
- 30 questions per person per day (change with `DAILY_LIMIT`); the IP address
  is stored only as a scrambled code for two days.
- The Anthropic key lives only in the Worker's secret `ANTHROPIC_API_KEY`.

## Deploy (dashboard, no command line)

1. Cloudflare dashboard → Storage & Databases → KV → Create a namespace named `sog-ask-limits`.
2. Workers & Pages → Create → Worker → name it `sog-ask` → Deploy.
3. Edit code → delete the sample → paste all of `dist/worker.js` → Deploy.
4. Worker → Settings → Bindings → Add → KV namespace: variable name `LIMITS`, namespace `sog-ask-limits`.
5. Worker → Settings → Variables and Secrets → Add → type Secret, name `ANTHROPIC_API_KEY`, value: your key.
6. Copy the address (`https://sog-ask.<you>.workers.dev`) and set it as `ASK_URL` in `index.html`.

## Rebuild

```bash
npm install
npm run build
```
