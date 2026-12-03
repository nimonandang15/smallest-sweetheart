import json, os, re

MOODS = {"happy": "yay", "sad": "sorry", "tired": "rest", "anxious": "breathe", "angry": "vent", "excited": "thrilling", "lonely": "company", "bored": "game"}
INPUT_DIR = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def words(text):
    return re.findall(r"\w+", text)


def names(text):
    return [w for w in words(text) if w != "I" and w[0].isupper()]


def answer(case):
    mood = MOODS[case["mood"]]
    triggers = {w.lower() for w in words(case["message"]) if len(w) >= 3}
    recalled = []
    for line in case["history"]:
        if line.startswith("user: "):
            text = line[6:]
            line_words = words(text)
            if any(len(w) >= 3 and w.lower() in triggers for w in line_words):
                for name in names(text):
                    if name not in recalled:
                        recalled.append(name)
    given = names(case["message"])
    reply_names = recalled + [n for n in given if n not in recalled]
    reply = " ".join([case["name"] + ",", mood, *reply_names, mood + "!"])
    return {"reply": reply, "remember": ["met " + n for n in given]}


os.makedirs(OUTPUT_DIR, exist_ok=True)
for filename in sorted(os.listdir(INPUT_DIR)):
    if filename.endswith(".in"):
        with open(os.path.join(INPUT_DIR, filename), encoding="utf-8") as handle:
            case = json.load(handle)
        result = answer(case)
        with open(os.path.join(OUTPUT_DIR, filename[:-3] + ".out"), "w", encoding="utf-8") as handle:
            handle.write(json.dumps(result, ensure_ascii=False) + "\n")
