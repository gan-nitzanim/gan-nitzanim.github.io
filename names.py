#!/usr/bin/env python3
"""מעדכן את שמות השירים ב-library.json לפי הרשימה של הנגן (song-names.csv).

זמני ההתחלה והסוף של כל שיר לא משתנים כאן. אחרי תיקון שם ברשימה:
python3 names.py  ואז git commit ו-git push.
"""
import csv, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
CSV = os.path.join(HERE, "..", "..", "..", "nitzanim-player", "song-names.csv")
LIB = os.path.join(HERE, "library.json")
PUBLIC = {("spring", 24): "אביב"}      # באתר הפתוח השם מופיע בקיצור


def dump(lib):
    j = lambda x: json.dumps(x, ensure_ascii=False)
    return "[\n" + ",\n".join(
        ' {"id":%s,"name":%s,"c":%s,"icon":%s,"songs":[\n%s\n ]}' % (
            j(a["id"]), j(a["name"]), j(a["c"]), j(a["icon"]), ",\n".join("  " + j(s) for s in a["songs"]))
        for a in lib) + "\n]\n"


def main():
    names = {}
    for r in csv.DictReader(open(CSV, encoding="utf-8-sig")):
        names[(r["תיקייה"].split("-", 1)[1], int(r["מספר"]))] = (r["שם השיר"] or "").strip()
    lib, changed = json.load(open(LIB, encoding="utf-8")), 0
    for a in lib:
        for s in a["songs"]:
            new = PUBLIC.get((a["id"], s["n"])) or names[(a["id"], s["n"])]
            if new != s.get("t", ""):
                print("%s %d: %s ← %s" % (a["name"], s["n"], new or "(בלי שם)", s.get("t", "(בלי שם)")))
                s.pop("t", None)
                if new:
                    s["t"] = new
                changed += 1
    open(LIB, "w", encoding="utf-8", newline="\n").write(dump(lib))
    print("עודכנו %d שמות" % changed)


if __name__ == "__main__":
    main()
