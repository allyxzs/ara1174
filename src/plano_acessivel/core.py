
"""Gradual week-by-week plan with a conservative growth cap. Pure core."""
import math

MAX_WEEKLY_GROWTH = 0.12  # never grow more than 12% per week

DEMO = {"goal": "Walk to the park gate", "weeks": 10, "start_level": 10,
        "target_level": 30, "sessions_per_week": 3, "unit": "minutes"}

LABELS = {
    "en": {"head": "Your gradual plan", "week": "Week", "reached": "Target reached",
           "final": "Final level", "sessions": "Total sessions", "growth": "Weekly growth",
           "milestone": "milestone — celebrate and rest an extra day",
           "ok": "The target is reachable within the safe 12%/week cap.",
           "capped": "The target needs faster growth than the safe cap allows: the plan reaches %.1f instead — add weeks rather than forcing pace.",
           "rest": "Rest days are built in: never train the same effort two days in a row."},
    "pt": {"head": "Seu plano gradual", "week": "Semana", "reached": "Alvo alcançado",
           "final": "Nível final", "sessions": "Sessões no total", "growth": "Crescimento semanal",
           "milestone": "marco — comemore e descanse um dia extra",
           "ok": "O alvo é alcançável dentro do teto seguro de 12%/semana.",
           "capped": "O alvo exige crescimento mais rápido que o teto seguro: o plano chega a %.1f — adicione semanas em vez de forçar o ritmo.",
           "rest": "Descanso embutido: nunca repita o mesmo esforço dois dias seguidos."},
    "es": {"head": "Tu plan gradual", "week": "Semana", "reached": "Objetivo alcanzado",
           "final": "Nivel final", "sessions": "Sesiones totales", "growth": "Crecimiento semanal",
           "milestone": "hito — celebra y descansa un día extra",
           "ok": "El objetivo es alcanzable dentro del tope seguro de 12%/semana.",
           "capped": "El objetivo exige crecer más rápido que el tope seguro: el plan llega a %.1f — añade semanas en vez de forzar el ritmo.",
           "rest": "Descanso incluido: nunca repitas el mismo esfuerzo dos días seguidos."},
}

def build_plan(goal="Goal", weeks=8, start_level=10.0, target_level=30.0,
               sessions_per_week=3, unit="minutes"):
    weeks = max(1, min(52, int(weeks)))
    start = max(0.1, float(start_level)); target = max(start, float(target_level))
    sessions = max(1, min(7, int(sessions_per_week)))
    needed = (target / start) ** (1.0 / weeks) - 1.0 if weeks else 0.0
    growth = min(needed, MAX_WEEKLY_GROWTH)
    levels, level = [], start
    for wk in range(1, weeks + 1):
        level = start * (1.0 + growth) ** wk
        levels.append({"week": wk, "level": round(min(level, target), 1),
                       "sessions": sessions, "milestone": wk % 4 == 0 or wk == weeks})
    final = levels[-1]["level"]
    return {"goal": goal, "unit": unit, "weeks": weeks, "start_level": start,
            "target_level": target, "sessions_per_week": sessions,
            "weekly_growth_pct": round(growth * 100, 1),
            "needed_growth_pct": round(needed * 100, 1),
            "final_level": final, "reached_pct": round(100 * final / target),
            "capped": needed > MAX_WEEKLY_GROWTH, "levels": levels}

def result_for(plan_input, lang="en"):
    t = LABELS.get(lang, LABELS["en"])
    p = build_plan(**{k: plan_input[k] for k in
                      ("goal", "weeks", "start_level", "target_level", "sessions_per_week", "unit")
                      if k in plan_input})
    lines = []
    for lv in p["levels"]:
        line = "%s %d: %.1f %s × %d" % (t["week"], lv["week"], lv["level"], p["unit"], lv["sessions"])
        if lv["milestone"]:
            line += " · " + t["milestone"]
        lines.append(line)
    lines.append((t["capped"] % p["final_level"]) if p["capped"] else t["ok"])
    lines.append(t["rest"])
    return {"score": p["reached_pct"], "headline": "%s — %s" % (t["head"], p["goal"]),
            "metrics": [{"label": t["reached"], "value": "%d%%" % p["reached_pct"]},
                        {"label": t["final"], "value": "%.1f %s" % (p["final_level"], p["unit"])},
                        {"label": t["sessions"], "value": str(p["weeks"] * p["sessions_per_week"])},
                        {"label": t["growth"], "value": "%.1f%%" % p["weekly_growth_pct"]}],
            "lines": lines, "plan": p}
