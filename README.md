# STORMY FX — OB56 TCP Bot

Free Fire OB56 TCP bot (STORMY FX branded). Multiple bots support via `user.env`.

## Run (PC)

```
pip install -r requirements.txt
python runall.py
```

## Run (VPS 24/7)

```
bash start.sh
```

Auto-restart ke saath chalega. Band karna ho to: `bash stop.sh`

## user.env

`user.env.example` copy karke `user.env` banao aur har bot ka UID/PASSWORD/REGION daalo:

```
UID1=...
PASSWORD1=...
REGION1=IND
```

## Files

- `main.py` — entry point
- `bot_core.py` — TCP online/chat, emote/spam
- `core.py` — login engine (OAuth + MajorLogin)
- `login_engine.py`, `Pb2/` — protobuf schemas
- `emotes.json`, `emote_menu.json` — emote data
