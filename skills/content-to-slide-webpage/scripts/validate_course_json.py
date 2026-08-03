#!/usr/bin/env python3
import json, sys
from pathlib import Path

TYPES = {"cover", "concept", "cards", "steps", "comparison", "example", "warning", "summary", "quiz"}
TOP = ["courseTitle", "courseSubtitle", "targetAudience", "learningObjectives", "chapters"]

def main():
    if len(sys.argv) != 2:
        raise SystemExit("usage: validate_course_json.py <course.json>")
    path = Path(sys.argv[1])
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    errors, ids = [], set()
    if "estimatedTime" in data: errors.append("estimatedTime is not allowed; do not invent or display estimated duration")
    for key in TOP:
        if key not in data: errors.append(f"missing top-level field: {key}")
    chapters = data.get("chapters", [])
    if not isinstance(chapters, list) or not chapters: errors.append("chapters must be a non-empty array")
    for ci, chapter in enumerate(chapters, 1):
        if "estimatedTime" in chapter: errors.append(f"chapter {ci}: estimatedTime is not allowed")
        cid = chapter.get("chapterId")
        if not cid: errors.append(f"chapter {ci}: missing chapterId")
        elif cid in ids: errors.append(f"duplicate id: {cid}")
        else: ids.add(cid)
        slides = chapter.get("slides", [])
        if not slides: errors.append(f"chapter {ci}: slides must be non-empty")
        else:
            if slides[0].get("type") != "cover": errors.append(f"chapter {ci}: first slide must be cover")
            if slides[-1].get("type") != "summary": errors.append(f"chapter {ci}: last slide must be summary")
        for si, slide in enumerate(slides, 1):
            sid, kind = slide.get("id"), slide.get("type")
            if not sid: errors.append(f"chapter {ci} slide {si}: missing id")
            elif sid in ids: errors.append(f"duplicate id: {sid}")
            else: ids.add(sid)
            if kind not in TYPES: errors.append(f"{sid or si}: unsupported type {kind!r}")
            if kind == "cards" and not 2 <= len(slide.get("cards", [])) <= 4: errors.append(f"{sid}: cards must contain 2-4 items")
            if kind == "steps" and not 3 <= len(slide.get("steps", [])) <= 6: errors.append(f"{sid}: steps must contain 3-6 items")
            if kind == "quiz":
                options = slide.get("options", [])
                if not 3 <= len(options) <= 4: errors.append(f"{sid}: quiz options must contain 3-4 items")
                if slide.get("answer") not in options: errors.append(f"{sid}: quiz answer must equal one option")
    if errors:
        print("INVALID")
        print("\n".join(f"- {e}" for e in errors))
        raise SystemExit(1)
    print(f"VALID: {len(chapters)} chapters, {sum(len(c.get('slides', [])) for c in chapters)} slides")

if __name__ == "__main__": main()
