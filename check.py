import json, os, socket, time, urllib.request, ssl
from datetime import datetime, timezone, timedelta

def tcp(host, port):
    t = time.time()
    try:
        with socket.create_connection((host, port), timeout=6):
            return True, f"{(time.time()-t)*1000:.0f} ms"
    except Exception:
        return False, "连接失败"

def http(url):
    t = time.time()
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "status-check"})
        with urllib.request.urlopen(req, timeout=10) as r:
            return True, f"HTTP {r.status} · {(time.time()-t):.2f} s"
    except urllib.error.HTTPError as e:
        # 404/410 means the app is gone (e.g. deleted test-app) — report down.
        # Other codes (403 etc.) still prove the host is alive.
        return e.code not in (404, 410), f"HTTP {e.code} · {(time.time()-t):.2f} s"
    except Exception:
        return False, "无响应"

items = []
def add(name, icon, result):
    items.append({"name": name, "icon": icon, "ok": result[0], "detail": result[1]})

add("CF 边缘节点", "☁️", http("https://" + os.environ["EDGETUNNEL_HOST"]))
add("东京服务器", "🗼", tcp(os.environ["TOKYO_HOST"], 443))
add("香港服务器", "🌃", tcp(os.environ["HK_HOST"], 443))
add("旧金山节点", "🌉", http("https://" + os.environ["UNIKRAFT_SF"]))
add("新加坡节点", "🦁", http("https://" + os.environ["UNIKRAFT_SG"]))
add("天长美食站", "🍜", http("https://suzhelab.com"))
add("美食站后端", "🚀", http("https://tianchang-food-backend.go.altare.global"))
add("胡萝卜大作战", "🥕", http("https://carrot-game.go.altare.global"))

now = datetime.now(timezone(timedelta(hours=8))).strftime("%Y-%m-%d %H:%M")
out = {"updated": now + " (北京时间)", "items": items}
with open("status.json", "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)
print(json.dumps(out, ensure_ascii=False))
