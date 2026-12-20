#!/usr/bin/env python3
"""保育共生地 LLM Wiki 檢查器。

用法：python3 scripts/check_wiki.py [--wiki-only | --slides-only]

檢查兩件事：
  A. Wiki lint：frontmatter、來源引用、連結、index 收錄、數字是否有來源
  B. 簡報對應：每張投影片是否標註 data-wiki，投影片上的數字是否都能在對應 Wiki 頁找到
❌ = 必須修正；⚠️ = 修正或登記到 wiki/open-questions.md
"""
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW, WIKI, SLIDES = ROOT / "raw", ROOT / "wiki", ROOT / "slides" / "index.html"
SPECIAL = {"index", "log", "open-questions"}

errors, warnings = [], []


def err(msg):
    errors.append(msg)


def warn(msg):
    warnings.append(msg)


def parse_front(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None, text
    meta = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    return meta, text[m.end():]


def norm_num(s):
    return s.replace(",", "")


NUM_RE = re.compile(r"\d[\d,]*(?:\.\d+)?")


# ---------- A. Wiki lint ----------
def check_wiki():
    source_ids = set()
    for f in sorted(RAW.glob("S*.md")):
        meta, _ = parse_front(f.read_text(encoding="utf-8"))
        if not meta or "id" not in meta or "url" not in meta:
            err(f"raw/{f.name}: 來源卡缺少 id 或 url")
            continue
        source_ids.add(meta["id"])

    pages = {f.stem: f for f in WIKI.glob("*.md")}
    index_text = pages["index"].read_text(encoding="utf-8") if "index" in pages else ""
    if not index_text:
        err("wiki/index.md 不存在")

    for slug, f in sorted(pages.items()):
        text = f.read_text(encoding="utf-8")
        meta, body = parse_front(text)
        where = f"wiki/{f.name}"
        if slug == "log":
            continue
        if meta is None or "title" not in meta:
            err(f"{where}: 缺少 frontmatter 或 title")
            meta = meta or {}
        declared = set(re.findall(r"S\d+", meta.get("sources", "")))
        cited = set(re.findall(r"\[(S\d+)\]", body))
        for s in sorted(cited - source_ids):
            err(f"{where}: 引用了不存在的來源 [{s}]")
        if slug not in SPECIAL:
            for s in sorted(cited - declared):
                err(f"{where}: 內文引用 [{s}] 但 frontmatter sources 沒列")
            for s in sorted(declared - cited):
                warn(f"{where}: frontmatter 列了 {s} 但內文沒用到")
            if not cited:
                err(f"{where}: 整頁沒有任何來源標註")
        for link in re.findall(r"\[\[([^\]]+)\]\]", body):
            if link not in pages:
                err(f"{where}: 連結 [[{link}]] 指向不存在的頁面")
        if slug not in SPECIAL and f"[[{slug}]]" not in index_text:
            err(f"{where}: 沒有收錄在 wiki/index.md")
        # 有數字但沒有來源標註的句子
        if slug not in SPECIAL:
            for line in body.splitlines():
                s = line.strip()
                if not s or s.startswith("#") or s.startswith("|---"):
                    continue
                # 去掉清單編號與 [[連結]] 再找數字（第 1 輪 lint 發現的誤判）
                bare = re.sub(r"\[\[[^\]]+\]\]", "", re.sub(r"^\d+\.\s", "", s))
                if NUM_RE.search(bare) and not re.search(r"\[S\d+\]", s):
                    warn(f"{where}: 有數字但沒標來源 → {s[:50]}")
    return pages


# ---------- B. 簡報對應檢查 ----------
class SlideParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.slides, self.cur, self.skip = [], None, 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "section" and "slide" in a.get("class", ""):
            self.cur = {"wiki": a.get("data-wiki"), "id": a.get("id", "?"), "text": []}
            self.slides.append(self.cur)
        elif self.cur is not None and (a.get("class", "").find("src") >= 0 or tag in ("script", "style")):
            self.skip += 1
        elif self.skip:
            self.skip += 1

    def handle_endtag(self, tag):
        if self.skip:
            self.skip -= 1
        elif tag == "section":
            self.cur = None

    def handle_data(self, data):
        if self.cur is not None and not self.skip:
            self.cur["text"].append(data)


def check_slides(pages):
    if not SLIDES.exists():
        print("   沒有 slides/，跳過簡報檢查")
        return
    p = SlideParser()
    p.feed(SLIDES.read_text(encoding="utf-8"))
    if not p.slides:
        err("slides/index.html: 找不到 <section class=\"slide\">")
    for s in p.slides:
        where = f"slides#{s['id']}"
        if not s["wiki"]:
            err(f"{where}: 沒有 data-wiki 標註取材頁")
            continue
        refs = [r.strip() for r in s["wiki"].split(",") if r.strip()]
        missing = [r for r in refs if r not in pages]
        for r in missing:
            err(f"{where}: data-wiki 指向不存在的 Wiki 頁 {r}")
        src_text = norm_num("".join(pages[r].read_text(encoding="utf-8") for r in refs if r in pages))
        text = " ".join(s["text"])
        for n in sorted(set(NUM_RE.findall(text))):
            if norm_num(n) not in src_text:
                err(f"{where}: 數字「{n}」在標註的 Wiki 頁（{', '.join(refs)}）找不到")
    print(f"   簡報共 {len(p.slides)} 張投影片")


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    pages = check_wiki() if mode != "--slides-only" else {f.stem: f for f in WIKI.glob("*.md")}
    if mode != "--wiki-only":
        check_slides(pages)
    print(f"   Wiki 共 {len(pages)} 頁，來源卡 {len(list(RAW.glob('S*.md')))} 張")
    for e in errors:
        print("❌", e)
    for w in warnings:
        print("⚠️ ", w)
    if not errors and not warnings:
        print("✅ 全部通過")
    elif not errors:
        print(f"✅ 沒有錯誤（{len(warnings)} 個提醒）")
    else:
        print(f"共 {len(errors)} 個錯誤、{len(warnings)} 個提醒")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
