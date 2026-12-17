"""Index local presentation references. Python 3.9+, standard library only."""
import hashlib
import json
import os
import re
import tempfile
import zipfile
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree as ET

EXT = set(".pptx .potx .ppt .key .pdf .png .jpg .jpeg .webp .heic".split())


def files(folder):
    for f in sorted(folder.iterdir()):
        if f.is_symlink() or f.name.startswith((".", "~$")):
            continue
        if f.is_dir() and f.suffix.lower() != ".key":
            yield from files(f)
        elif f.suffix.lower() in EXT and (f.is_dir() or f.is_file()):
            yield f


def fingerprint(path):
    h = hashlib.sha256()
    parts = [path] if path.is_file() else sorted(path.rglob("*"))
    for part in parts:
        if part.is_symlink() or not part.is_file():
            continue
        if part != path:
            h.update(str(part.relative_to(path)).encode() + b"\0")
            h.update(str(part.stat().st_size).encode() + b"\0")
        with part.open("rb") as src:
            for chunk in iter(lambda: src.read(1024 * 1024), b""):
                h.update(chunk)
    return h.hexdigest()


def measure(path):
    if path.suffix.lower() not in (".pptx", ".potx"):
        return {"review": "仅登记文件，须另行打开查看"}
    counts = {k: Counter() for k in ("colors", "fonts", "points", "shadows")}
    with zipfile.ZipFile(path) as z:
        pages = [f for f in z.infolist() if re.fullmatch(r"ppt/slides/slide\d+\.xml", f.filename)]
        if not pages:
            raise ValueError("找不到幻灯片")
        if sum(f.file_size for f in pages) > 128 * 1024**2:
            return {"pages": len(pages), "review": "文件过大，跳过结构统计"}
        for page in pages:
            data = z.read(page)
            if b"<!DOCTYPE" in data.upper():
                raise ValueError("不支持包含 DTD 的页面")
            for node in ET.fromstring(data).iter():
                tag = node.tag.split("}")[-1]
                if tag == "srgbClr" and node.get("val"):
                    counts["colors"][node.get("val")] += 1
                if node.get("typeface"):
                    counts["fonts"][node.get("typeface")] += 1
                if tag in ("rPr", "defRPr") and node.get("sz"):
                    counts["points"][int(node.get("sz")) / 100] += 1
                if tag == "outerShdw":
                    counts["shadows"][tuple(node.get(k) for k in ("blurRad", "dist", "dir"))] += 1
    return {"pages": len(pages), **{k: v.most_common(8) for k, v in counts.items()}}


def main():
    base = Path(os.environ.get("PPT_STYLE_HOME") or Path.home() / "PPT-Style-Library").expanduser()
    root, cache = base / "templates", base / "index.json"
    if any(p.is_symlink() for p in (base, root, cache, base / "profiles")):
        raise SystemExit("请使用真实的资料目录")
    for folder in (root, base / "profiles"):
        folder.mkdir(parents=True, exist_ok=True)
    print("模板目录", root)
    old = json.loads(cache.read_text(encoding="utf-8")) if cache.exists() else {}
    new = {}
    for f in files(root):
        rel = f.relative_to(root).as_posix()
        group = rel.split("/")[0] if "/" in rel else f.stem
        row = {"style": group}
        prev = old.get(rel, {})
        try:
            row["sha256"] = fingerprint(f)
            if row["sha256"] == prev.get("sha256") and "data" in prev:
                row["data"] = prev["data"]
            else:
                row["data"] = measure(f)
        except (OSError, ValueError, RuntimeError, ET.ParseError, zipfile.BadZipFile) as exc:
            row["error"] = str(exc)
        status = "读取失败" if "error" in row else "新增" if not prev else "更新" if row != prev else "已索引"
        print(status, rel, row.get("error", ""))
        new[rel] = row
    for removed in sorted(old.keys() - new.keys()):
        print("已移出", removed)
    if new != old or not cache.exists():
        with tempfile.NamedTemporaryFile(dir=base, mode="w", encoding="utf-8", delete=False) as tmp:
            json.dump(new, tmp, ensure_ascii=False, indent=2)
        os.replace(tmp.name, cache)
    print("共", len(new), "个文件。视觉分析与风格卡由智能体完成。")


if __name__ == "__main__":
    main()
