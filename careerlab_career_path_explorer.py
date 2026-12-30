# role: (median_salary_inr_lpa, years_typical, [skills])
ROLES = {
    "AI Intern": (6, 1, ["Python", "ML basics"]),
    "Junior AI Engineer": (12, 2, ["Python", "ML", "APIs"]),
    "AI Engineer": (20, 3, ["Deep Learning", "MLOps", "Cloud"]),
    "Senior AI Engineer": (35, 3, ["System Design", "Mentoring", "LLMs"]),
    "ML Lead": (50, 3, ["Team Leadership", "Roadmapping", "Architecture"]),
    "AI Architect": (55, 4, ["Distributed Systems", "Strategy"]),
    "Data Scientist": (18, 3, ["Statistics", "SQL", "Experimentation"]),
    "Product Manager (AI)": (40, 3, ["Product Strategy", "Analytics", "Stakeholders"]),
    "Founder / CTO": (80, 5, ["Business", "Fundraising", "Leadership"]),
}
EDGES = {
    "AI Intern": ["Junior AI Engineer", "Data Scientist"],
    "Junior AI Engineer": ["AI Engineer", "Data Scientist"],
    "AI Engineer": ["Senior AI Engineer", "Product Manager (AI)"],
    "Senior AI Engineer": ["ML Lead", "AI Architect", "Founder / CTO"],
    "Data Scientist": ["AI Engineer", "Product Manager (AI)"],
    "ML Lead": ["Founder / CTO"],
    "AI Architect": ["Founder / CTO"],
    "Product Manager (AI)": ["Founder / CTO"],
    "Founder / CTO": [],
}

def all_paths(start, goal, path=None):
    path = (path or []) + [start]
    if start == goal:
        return [path]
    results = []
    for nxt in EDGES.get(start, []):
        if nxt not in path:
            results.extend(all_paths(nxt, goal, path))
    return results

def path_stats(path):
    years = sum(ROLES[r][1] for r in path[:-1])
    skills = []
    for r in path:
        for s in ROLES[r][2]:
            if s not in skills:
                skills.append(s)
    start_sal, end_sal = ROLES[path[0]][0], ROLES[path[-1]][0]
    return years, skills, round(end_sal / start_sal, 1)

def main():
    start, goal = "AI Intern", "Founder / CTO"
    paths = all_paths(start, goal)
    print(f"=== Career Path Explorer: {start} -> {goal} ===")
    print(f"Found {len(paths)} possible routes\n")
    ranked = sorted(paths, key=lambda p: path_stats(p)[0])
    for i, path in enumerate(ranked, 1):
        years, skills, multiple = path_stats(path)
        print(f"Route {i} (~{years} years, salary x{multiple}):")
        print("  " + " -> ".join(path))
        print(f"  Skills to build: {', '.join(skills)}\n")
    fastest = ranked[0]
    print(f"Fastest route: {' -> '.join(fastest)}")
    print(f"Salary journey: {ROLES[start][0]} LPA -> {ROLES[goal][0]} LPA")

if __name__ == "__main__":
    main()
