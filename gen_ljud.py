#!/usr/bin/env python3
"""Genererar mp3 för varje mening appen säger (ur data.js) + lines.js.

    SHIPHOLM_API_KEY=… python3 gen_ljud.py

Röst: Shipholms omni (krediteras i index.html).
"""
import hashlib, json, os, shutil, subprocess, sys, time, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PUB = os.path.join(HERE, "public")
LJUD = os.path.join(PUB, "ljud")
ROSTEN = "/opt/data/projects/skolappar-next/tools/rosten.js"

os.makedirs(LJUD, exist_ok=True)
raw = subprocess.check_output(["node", "-e",
    "const D=require('./public/data.js');console.log(JSON.stringify(D.meningar()))"], cwd=HERE)
meningar = json.loads(raw)
print(f"{len(meningar)} meningar")


def hid(t):
    return hashlib.md5(t.encode("utf-8")).hexdigest()[:10]


# Shipholm's voice `omni` through the speak tool on Shipholm's MCP API. The key is read from the
# environment (SHIPHOLM_API_KEY) and never written to the repository. The app credits the voice on
# its start screen and in full in the teacher box of index.html.
SHIPHOLM_MCP = "https://api.shipholm.com/mcp"
OMNI_SPEED = 0.95  # a little slower, like the old "-4%"


def _mcp(body, sid=None):
    key = os.environ.get("SHIPHOLM_API_KEY")
    if not key:
        raise SystemExit("SHIPHOLM_API_KEY saknas (en API-nyckel till Shipholm)")
    h = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream",
         "Authorization": "Bearer " + key}
    if sid:
        h["Mcp-Session-Id"] = sid
    req = urllib.request.Request(SHIPHOLM_MCP, json.dumps(body).encode("utf-8"), h)
    with urllib.request.urlopen(req, timeout=600) as r:
        t = r.read().decode("utf-8")
        sid = r.headers.get("Mcp-Session-Id") or sid
    if not t.lstrip().startswith("{"):
        t = [l[5:] for l in t.splitlines() if l.startswith("data:")][-1]
    return json.loads(t), sid


def speak_omni(rader):
    """rader: [(fid, text), …] -> {fid: url} for the lines omni read (never nst's stand-in)."""
    _, sid = _mcp({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {
        "protocolVersion": "2025-06-18", "capabilities": {},
        "clientInfo": {"name": "skolappar-mp3", "version": "1"}}})
    r, _ = _mcp({"jsonrpc": "2.0", "id": 2, "method": "tools/call", "params": {
        "name": "speak", "arguments": {"voice": "omni", "speed": OMNI_SPEED,
                                       "lines": [{"id": i, "text": t} for i, t in rader]}}}, sid)
    res = r.get("result") or {}
    out = res.get("structuredContent")
    if out is None:
        out = json.loads((res.get("content") or [{}])[0].get("text") or "{}")
    return {f["id"]: f["url"] for f in out.get("files", [])
            if f.get("read_by", "omni") == "omni"}


def synth_alla(rader):
    """rader: [(fid, text), …]. Makes the files that are missing, 20 lines per call, one call at a
    time (omni runs on a single GPU). Returns the set of fids that have a file."""
    def finns(fid):
        p = os.path.join(LJUD, fid + ".mp3")
        return os.path.exists(p) and os.path.getsize(p) > 400
    kvar = [(f, t) for f, t in dict(rader).items() if not finns(f)]
    for forsok in range(6):
        if not kvar:
            break
        if forsok:
            time.sleep(60)  # omni away: wait, then only the lines that are left
        for n in range(0, len(kvar), 20):
            for fid, url in speak_omni(kvar[n:n + 20]).items():
                urllib.request.urlretrieve(url, os.path.join(LJUD, fid + ".mp3"))
            print(f"{min(n + 20, len(kvar))}/{len(kvar)}", flush=True)
        kvar = [(f, t) for f, t in kvar if not finns(f)]
    return {f for f, _ in rader if finns(f)}


klara = synth_alla([(hid(t), t) for t in meningar])
saknas = [t for t in meningar if hid(t) not in klara]
if saknas:
    raise RuntimeError("omni gav ingen fil för: " + " | ".join(saknas))

lines = {t: hid(t) for t in meningar}
with open(os.path.join(LJUD, "lines.js"), "w", encoding="utf-8") as f:
    f.write("/* Genererad av gen_ljud.py – en mp3 per mening appen säger. */\n")
    f.write("window.__ROST = " + json.dumps(lines, ensure_ascii=False, indent=1) + ";\n")
shutil.copy(ROSTEN, os.path.join(LJUD, "rosten.js"))
print(f"{len(lines)} filer i {LJUD}")