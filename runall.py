import os, sys, subprocess, time

def parse_accounts(env_path):
    data = {}
    if os.path.exists(env_path):
        for line in open(env_path, encoding="utf-8", errors="replace"):
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            data[k.strip().upper()] = v.strip().strip('"').strip("'")
    accounts = []
    i = 1
    while f"UID{i}" in data and data.get(f"PASSWORD{i}"):
        accounts.append({
            "uid": data[f"UID{i}"],
            "password": data[f"PASSWORD{i}"],
            "region": data.get(f"REGION{i}", "IND"),
        })
        i += 1
    if not accounts and data.get("UID") and data.get("PASSWORD"):
        accounts.append({
            "uid": data["UID"],
            "password": data["PASSWORD"],
            "region": data.get("REGION", "IND"),
        })
    return accounts

def main():
    base = os.path.dirname(os.path.abspath(__file__))
    os.chdir(base)
    accounts = parse_accounts(os.path.join(base, "user.env"))
    if not accounts:
        print("[ERROR] user.env me koi bot nahi mila. UID1/PASSWORD1 daalo.")
        return
    print(f"STORMY FX - {len(accounts)} bot(s) start ho rahe hain...")
    procs = {}
    def spawn(idx, acc):
        env = dict(os.environ)
        env["UID"] = acc["uid"]
        env["PASSWORD"] = acc["password"]
        env["REGION"] = acc["region"]
        env["BOT_LABEL"] = f"BOT-{idx+1}"
        env["PYTHONIOENCODING"] = "utf-8"
        p = subprocess.Popen([sys.executable, os.path.join(base, "main.py")], env=env, cwd=base)
        procs[idx] = p
        print(f"[BOT-{idx+1}] start ho gaya (UID {acc['uid']})")
    for i, acc in enumerate(accounts):
        spawn(i, acc)
    try:
        while True:
            for i, acc in enumerate(accounts):
                p = procs.get(i)
                if p is None or p.poll() is not None:
                    print(f"[BOT-{i+1}] band ho gaya, 5 sec me restart...")
                    time.sleep(5)
                    spawn(i, acc)
            time.sleep(2)
    except KeyboardInterrupt:
        print("Sab bots band ho rahe hain...")
        for p in procs.values():
            try:
                p.terminate()
            except Exception:
                pass

if __name__ == "__main__":
    main()
