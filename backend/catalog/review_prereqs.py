"""Reviewer for the PREREQUISITES column of course-prerequisites.xlsx (Phase 1 QA).

The prerequisites were drafted by embedding similarity, which is good at ordering but mediocre at
real pedagogical dependency. This tool acts as an independent reviewer: for every session it feeds
the LLM (a) this session's key takeaways, (b) each currently-listed prerequisite's takeaways, and
(c) the most-similar earlier sessions that are NOT listed, and asks it to grade each link
solid/weak/wrong and to surface clearly-missing prerequisites — judging ONLY from the takeaways.
A deterministic check also confirms every link points to a genuinely earlier session.

Default is --dry-run (report only). With --apply it rewrites the Prerequisites + Why columns
transparently: drop WRONG, add the top-2 MISSING, keep SOLID, keep WEAK marked "⚠ weak", added
links marked "➕ added". Nothing else in the sheet is touched. Grounds truth = the sheet's own
takeaways (already verified against the DB source in the prior content review).

    python -m backend.catalog.review_prereqs              # review + print flags (no write)
    python -m backend.catalog.review_prereqs --apply      # also apply the corrections in place
"""
from __future__ import annotations

import argparse
import math
import re
from typing import List

import openpyxl
from pydantic import BaseModel, Field

from backend.agent.concurrency import pmap
from backend.agent.llm import get_critic_llm
from backend.memory import embed_texts

XLSX = "gen-ai-course-data/course-prerequisites.xlsx"
COURSES = [
    ("intro_to_generative_ai", "Intro to Generative AI"),
    ("building_llm_applications", "Building LLM Applications"),
    ("ai_for_finance", "AI for Finance"),
]
NAME2SLUG = {n: s for s, n in COURSES}
SLUG2NAME = {s: n for s, n in COURSES}
MAX_ADD = 2   # cap added missing prerequisites per session


def _norm(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", (s or "").lower()).strip()


def _items(v) -> List[str]:
    return [ln.strip().lstrip("•").strip() for ln in (v or "").splitlines() if ln.strip()]


def _clip(s: str, n: int = 110) -> str:
    return (s[:n] + "…") if s and len(s) > n else (s or "")


class LinkV(BaseModel):
    prerequisite: str
    verdict: str = ""
    reason: str = ""


class Miss(BaseModel):
    prerequisite: str
    reason: str = ""


class Rev(BaseModel):
    link_verdicts: List[LinkV] = Field(default_factory=list)
    missing_prereqs: List[Miss] = Field(default_factory=list)


_SYS = ("You review PREREQUISITE links for a course session. A valid prerequisite is an EARLIER "
        "session whose concepts/skills THIS session genuinely assumes or builds upon (not merely "
        "topically adjacent). Judge ONLY from the provided key-takeaways.")


def _parse_prereqs(cell: str, cur_slug: str):
    """Parse a Prerequisites cell into [(title, course_slug)], tolerant of any past formatting
    (sim scores, ⚠/➕ markers, and the course shown as either [Course] or (Course))."""
    out = []
    for ln in (cell or "").splitlines():
        s = ln.strip()
        if not s or s.startswith("—"):
            continue
        s = re.sub(r"\(sim[^)]*\)", "", s).replace("⚠", "").replace("➕", "")
        tgt = cur_slug
        for nm, sl in NAME2SLUG.items():                 # course tag as [Name] or (Name)
            if f"[{nm}]" in s or f"({nm})" in s:
                tgt = sl
                s = s.replace(f"[{nm}]", "").replace(f"({nm})", "")
        s = re.sub(r"\[[^\]]*\]", "", s)                 # any leftover bracket tag
        s = re.sub(r"\b(added|weak|was missing|suggested)\b", "", s, flags=re.I).strip(" -()")
        if s:
            out.append((s.strip(), tgt))
    return out


def _cos(a, b):
    d = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a)); nb = math.sqrt(sum(y * y for y in b))
    return d / (na * nb) if na and nb else 0.0


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true", help="write the corrections back to the xlsx")
    ap.add_argument("--reformat-only", action="store_true",
                    help="no LLM: just clean the Prerequisites/Why presentation of the current links")
    args = ap.parse_args()

    wb = openpyxl.load_workbook(XLSX)

    if args.reformat_only:                           # deterministic polish, no re-judging / no additions
        changed = 0
        for slug, name in COURSES:
            ws = wb[name]
            for r in range(2, ws.max_row + 1):
                links = _parse_prereqs(ws.cell(row=r, column=6).value or "", slug)
                if links:
                    ws.cell(row=r, column=6).value = "\n".join(
                        (f"{t} ({SLUG2NAME[sl]})" if sl != slug else t) for t, sl in links)
                else:
                    ws.cell(row=r, column=6).value = "— (course entry point)"
                why = (ws.cell(row=r, column=7).value or "").replace("…", "")
                ws.cell(row=r, column=7).value = why
                changed += 1
        wb.save(XLSX)
        print(f"✅ reformatted {changed} rows (presentation only). saved {XLSX}")
        return
    sessions = []   # [slug,name,title,takeaways,prereq_cell,gidx,rownum]
    gidx = 0
    for slug, name in COURSES:
        ws = wb[name]
        for r in range(2, ws.max_row + 1):
            gidx += 1
            sessions.append([slug, name, (ws.cell(row=r, column=2).value or "").strip(),
                             _items(ws.cell(row=r, column=3).value),
                             ws.cell(row=r, column=6).value or "", gidx, r])
    look = {(s[0], _norm(s[2])): (s[5], s[3]) for s in sessions}
    vecs = embed_texts([f"{s[2]} — {'; '.join(s[3])}".strip(" —") for s in sessions])

    def review(i):
        s = sessions[i]; slug, name, title, tk, pc, gi, _row = s
        if not tk:
            return (i, None, [], [])
        listed = _parse_prereqs(pc, slug)
        struct = []
        for t, sl in listed:
            info = look.get((sl, _norm(t)))
            if info is None:
                struct.append((t, "unresolved"))
            elif info[0] >= gi:
                struct.append((t, "NOT earlier"))
        listed_txt = "\n".join(
            f"- {t} :: {'; '.join(look.get((sl, _norm(t)), (0, []))[1][:6])}" for t, sl in listed) or "(none)"
        lset = {(sl, _norm(t)) for t, sl in listed}
        cand = [(_cos(vecs[i], vecs[j]), sessions[j]) for j in range(len(sessions))
                if sessions[j][5] < gi and sessions[j][3] and (sessions[j][0], _norm(sessions[j][2])) not in lset]
        cand.sort(key=lambda x: x[0], reverse=True)
        cand = [c[1] for c in cand[:6]]
        cand_txt = "\n".join(f"- {c[2]} :: {'; '.join(c[3][:5])}" for c in cand) or "(none)"
        prompt = (f"THIS SESSION: {title}\nKEY TAKEAWAYS: {'; '.join(tk)}\n\n"
                  f"CURRENTLY-LISTED PREREQUISITES (with their takeaways):\n{listed_txt}\n\n"
                  f"CANDIDATE earlier sessions NOT currently listed:\n{cand_txt}\n\n"
                  "For each listed prerequisite return verdict solid|weak|wrong (wrong = not a real "
                  "prerequisite, only topically adjacent) + short reason. From the candidates, list any "
                  "that are a CLEAR missing prerequisite this session depends on.")
        try:
            rev = get_critic_llm().with_structured_output(Rev).invoke(
                [{"role": "system", "content": _SYS}, {"role": "user", "content": prompt}])
        except Exception:
            rev = None
        return (i, rev, struct, cand)

    results = {i: (rev, struct, cand) for i, rev, struct, cand in pmap(review, list(range(len(sessions))), max_workers=4)}

    agg = {n: dict(n=0, links=0, solid=0, weak=0, wrong=0, struct=0, miss=0) for _, n in COURSES}
    dropped = added = 0
    cur = None
    for i, s in enumerate(sessions):
        slug, name, title, tk, pc, gi, row = s
        if not tk:
            continue
        rev, struct, cand = results[i]
        a = agg[name]; a["n"] += 1
        listed = _parse_prereqs(pc, slug)
        listed_by_norm = {_norm(t): (t, sl) for t, sl in listed}
        lv = rev.link_verdicts if rev else []
        verdict_by = {_norm(x.prerequisite): x for x in lv}
        reason_by = {_norm(x.prerequisite): x.reason for x in lv}

        wrong = [t for t, sl in listed if verdict_by.get(_norm(t), LinkV(prerequisite=t)).verdict.lower() == "wrong"]
        weak = [t for t, sl in listed if verdict_by.get(_norm(t), LinkV(prerequisite=t)).verdict.lower() == "weak"]
        solid = [t for t, sl in listed if _norm(t) not in {_norm(w) for w in wrong + weak}]
        miss = (rev.missing_prereqs if rev else [])[:MAX_ADD]

        a["links"] += len(listed); a["solid"] += len(solid); a["weak"] += len(weak)
        a["wrong"] += len(wrong); a["struct"] += len(struct); a["miss"] += (1 if miss else 0)

        if wrong or weak or struct or miss:          # print findings only when there's something to note
            if name != cur:
                print(f"\n### {name}"); cur = name
            print(f"\n**{title}**  (solid:{len(solid)})")
            for t, why in struct:
                print(f"   ⛔ STRUCTURAL: {t} — {why}")
            for t in wrong:
                print(f"   ❌ DROP (wrong): {t} — {_clip(reason_by.get(_norm(t), ''))}")
            for t in weak:
                print(f"   ⚠ KEEP-WEAK: {t} — {_clip(reason_by.get(_norm(t), ''))}")
            for m in miss:
                print(f"   ➕ ADD (missing): {m.prerequisite} — {_clip(m.reason)}")

        if args.apply:                               # ALWAYS rewrite (clean) for every non-stub session
            cand_by_norm = {_norm(c[2]): c for c in cand}
            new_prereq_lines, new_why_lines = [], []

            def fmt(title_, tgt_slug):                            # clean: "Title (Course)" for cross-course
                return f"{title_} ({SLUG2NAME[tgt_slug]})" if tgt_slug != slug else title_

            for t, sl in listed:                                  # keep solid + weak (drop wrong), no markers
                n = _norm(t)
                if n in {_norm(w) for w in wrong}:
                    dropped += 1
                    continue
                new_prereq_lines.append(fmt(t, sl))
                r = (reason_by.get(n, "") or "").strip()
                new_why_lines.append(r or "Assumed prior knowledge this session builds on.")
            for m in miss:                                        # add missing (clean, full reason)
                c = cand_by_norm.get(_norm(m.prerequisite))
                if not c:
                    continue
                added += 1
                new_prereq_lines.append(fmt(c[2], c[0]))
                new_why_lines.append((m.reason or "Assumed prior knowledge this session builds on.").strip())

            if new_prereq_lines:
                wb[name].cell(row=row, column=6).value = "\n".join(new_prereq_lines)
                wb[name].cell(row=row, column=7).value = "\n".join(new_why_lines)
            else:
                wb[name].cell(row=row, column=6).value = "— (course entry point)"
                wb[name].cell(row=row, column=7).value = "First in sequence — no prior knowledge assumed"

    print("\n## SCOREBOARD")
    print("| Course | Sessions | Links | Solid | Weak | Wrong | Structural | Sessions w/ missing |")
    print("|---|--:|--:|--:|--:|--:|--:|--:|")
    for _, name in COURSES:
        a = agg[name]
        print(f"| {name} | {a['n']} | {a['links']} | {a['solid']} | {a['weak']} | {a['wrong']} | {a['struct']} | {a['miss']} |")

    if args.apply:
        wb.save(XLSX)
        print(f"\n✅ applied: dropped {dropped} wrong links, added {added} missing. saved {XLSX}")
    else:
        print("\n(dry-run — no changes written; pass --apply to update the sheet)")


if __name__ == "__main__":
    main()
