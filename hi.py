import sys
import requests
import base64
import json
import threading
import uuid
import random
from pystyle import Colors, Colorate, Center

quangthangcoder = 0.001
installationIdCache = {}

def printInfo(label, value):
    labelStr = str(label).strip().upper()
    length = 22
    dots = ">" * max(1, length - len(labelStr))
    print(f"     {Colors.yellow}{labelStr} {Colors.dark_gray}{dots} {Colors.cyan}{value}{Colors.reset}", flush=True)

def printSuccess(msg):
    print(f"\n  {Colors.green}[ SUCCESS ] {Colors.white}{msg}{Colors.reset}", flush=True)

def banner():
    if sys.stdout.encoding != "utf-8":
        sys.stdout.reconfigure(encoding="utf-8")
    with open("module/banner.env", "r", encoding="utf-8") as f:
        bannerText = f.read()
    print(Colorate.Vertical(Colors.blue_to_purple, Center.XCenter(bannerText)), flush=True)
    with open("module/in4.env", "r", encoding="utf-8") as f:
        for line in f:
            if ":" in line:
                key, val = line.split(":", 1)
                print(f"{Colors.purple}[{key.strip()}] {Colors.white}{val.strip()}", flush=True)
    print(f"{Colors.dark_gray}{'-' * 50}{Colors.reset}", flush=True)

def nananaanhdomixi(token):
    if token not in installationIdCache:
        snowflake = random.randint(10**17, 10**18)
        randomPart = base64.urlsafe_b64encode(uuid.uuid4().bytes[:20]).decode().rstrip("=")
        installationIdCache[token] = f"{snowflake}.{randomPart}"
    return installationIdCache[token]

def getHeaders(token):
    superProps = {
        "os": "Windows",
        "browser": "Chrome",
        "device": "",
        "system_locale": "vi",
        "has_client_mods": False,
        "browser_user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36",
        "browser_version": "146.0.0.0",
        "os_version": "10",
        "referrer": "",
        "referring_domain": "",
        "referrer_current": "",
        "referring_domain_current": "",
        "release_channel": "stable",
        "client_build_number": 521447,
        "client_event_source": None,
        "client_launch_id": str(uuid.uuid4()),
        "launch_signature": str(uuid.uuid4()),
        "client_heartbeat_session_id": str(uuid.uuid4()),
        "client_app_state": "unfocused",
    }
    encodedProps = base64.b64encode(json.dumps(superProps).encode()).decode()
    return {
        "Authorization": token,
        "Content-Type": "application/json",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36",
        "X-Discord-Locale": "vi",
        "X-Discord-Timezone": "Asia/Saigon",
        "X-Debug-Options": "bugReporterEnabled",
        "X-Super-Properties": encodedProps,
        "X-Discord-Features": "holidays",
        "X-Installation-Id": nananaanhdomixi(token),
        "Accept": "*/*",
        "Accept-Encoding": "gzip, deflate, br, zstd",
        "Accept-Language": "vi,zh-CN;q=0.9,zh;q=0.8",
        "Origin": "https://discord.com",
        "Referer": "https://discord.com/channels/@me",
        "Sec-CH-UA": '"Chromium";v="146", "Not-A.Brand";v="24", "Google Chrome";v="146"',
        "Sec-CH-UA-Mobile": "?0",
        "Sec-CH-UA-Platform": '"Windows"',
        "Sec-Fetch-Dest": "empty",
        "Sec-Fetch-Mode": "cors",
        "Sec-Fetch-Site": "same-origin",
    }

def quangthang(token):
    return token[:12] + "***" + token[-8:]

def callApi(token, idx, lock, results):
    headers = getHeaders(token)
    base = "https://discord.com/api/v9/gorilla/activity/gathering"
    homnayemonko = quangthang(token)

    r1 = requests.post(f"{base}/start", headers=headers)
    startData = {}
    try:
        startData = r1.json()
    except Exception:
        pass

    with lock:
        if r1.status_code != 200:
            return
        xp = startData.get("user_data", {}).get("xp", "?")
        lvl = startData.get("user_data", {}).get("level", "?")
        print(f"  {Colors.dark_gray}[RUN] >> [{Colors.cyan}{homnayemonko}{Colors.dark_gray} | {Colors.yellow}XP: {xp} | LV: {lvl}{Colors.dark_gray}]{Colors.reset}\n", flush=True)

    r2 = requests.post(f"{base}/complete", headers=headers)
    completeData = {}
    try:
        completeData = r2.json()
    except Exception:
        pass

    with lock:
        if r2.status_code != 200:
            return
        changes = completeData.get("changes", {})
        lvl = completeData.get("user_data", {}).get("level", 0)
        xp = completeData.get("user_data", {}).get("xp", "?")
        changesStr = json.dumps(changes, ensure_ascii=False) if changes else "none"
        printSuccess(f"{homnayemonko} | XP: {xp} | LV: {lvl}  Changes: {changesStr}\n")
        results[idx] = lvl

def runAll(tokens, run, lock):
    results = {}
    threads = []
    for i, token in enumerate(tokens, 1):
        t = threading.Thread(target=callApi, args=(token, i, lock, results))
        threads.append(t)
        t.start()
    for t in threads:
        t.join()
    return results

def main():
    banner()
    tokensInput = input(f" {Colors.yellow}[?]{Colors.white} Nhập token:\n > {Colors.reset}").strip()
    tokens = [t.strip() for t in tokensInput.split(",") if t.strip()]

    if not tokens:
        return

    lock = threading.Lock()
    maxLevel = 100
    run = 1
    while True:
        results = runAll(tokens, run, lock)
        if results and all(lvl >= maxLevel for lvl in results.values()):
            break
        run += 1

    printSuccess("All token đạt max lv 100. xong")

if __name__ == "__main__":
    main()