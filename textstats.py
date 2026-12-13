import json


def file_stats(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            text = f.read()
            count1 = len(text.splitlines())
            count2 = len(text.split())
            count3 = len(text)
            return {"lines": count1, "words": count2, "chars": count3}
    except FileNotFoundError:
        return None


def stats_to_json(path, out="stats.json"):
    stats = file_stats(path)
    if stats is None:
        print("Файл не найден")
        return
    with open(out, "w", encoding="utf-8") as f:
        json.dump(stats, f, ensure_ascii=False, indent=2)


def merge_stats(*paths):
    files = 0
    missing = 0
    lines = 0
    words = 0
    chars = 0
    for n in paths:
        stats = file_stats(n)
        if stats is None:
            missing += 1
        else:
            files += 1
            lines += stats["lines"]
            words += stats["words"]
            chars += stats["chars"]
    return {
        "files": files,
        "missing": missing,
        "lines": lines,
        "words": words,
        "chars": chars,
    }


# print(merge_stats("a.txt", "b.txt"))
# print(merge_stats("a.txt", "нет.txt"))
# print(merge_stats())


def save_json(data, path):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
