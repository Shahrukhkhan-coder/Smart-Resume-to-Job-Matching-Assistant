import argparse
import json
import random
from datetime import datetime, timedelta
from pathlib import Path

END_DATE = datetime(2026, 12, 22, 23, 59, 59)
START_DATE = datetime(2026, 6, 22, 0, 0, 0)

SKILL_VARIANTS = {
    "Python": ["Python", "python", "PYTHON", "Python ", " python"],
    "SQL": ["SQL", "sql", "Sql", "SQL "],
    "Machine Learning": ["Machine Learning", "machine learning", "ML", "ml"],
    "Excel": ["Excel", "excel", "EXCEL", "Excel "],
    "Power BI": ["Power BI", "power bi", "PowerBI", "Power Bi"],
    "Node.js": ["Node.js", "NodeJS", "node.js", "Node JS", "nodejs"],
    "React": ["React", "react", "ReactJS", "React.js"],
    "Java": ["Java", "java", "JAVA"],
    "JavaScript": ["JavaScript", "Javascript", "javascript", "JS", "js"],
    "Communication": ["Communication", "communication", "Communcation", "Communication "],
    "Accounting": ["Accounting", "accounting", "Accounts"],
    "Marketing": ["Marketing", "marketing", "Digital Marketing"],
    "Django": ["Django", "django", "DJANGO"],
    "Pandas": ["Pandas", "pandas", "PANDAS"],
    "Tableau": ["Tableau", "tableau", "TABLEAU"],
}
ALL_CANONICAL = sorted(SKILL_VARIANTS.keys())
CITIES = ["Faisalabad", "Hyderabad", "Islamabad", "Karachi", "Lahore", "Multan", "Peshawar", "Rawalpindi"]
FIRST = ["Ahmed", "Ali", "Ayesha", "Bilal", "Fatima", "Hamza", "Hassan", "Hira", "Mahnoor", "Noor", "Sara", "Umar", "Usman", "Zainab"]
LAST = ["Ahmed", "Ali", "Butt", "Hussain", "Iqbal", "Khan", "Malik", "Qureshi", "Raza", "Shah"]
RESUME_TEMPLATES = [
    "{name} is a {level} with {exp} years of experience. Skilled in {skills}. Looking for opportunities in {city}.",
    "{level} professional based in {city}. Experience: {exp} years. Core skills: {skills}.",
    "Resume of {name}. {level}. Skills: {skills}. City: {city}.",
    "{name} - {level} | {city} | Skills: {skills}",
    "Fresh graduate from {city}. Interested in {skills}. Seeking entry-level role.",
]
JOB_TITLES = ["Accountant", "Backend Developer", "Business Analyst", "Data Analyst", "Frontend Developer", "Full Stack Developer", "HR Officer", "ML Intern", "Marketing Executive", "Python Developer"]

def _random_date(rng, start, end):
    delta = end - start
    return start + timedelta(days=rng.randint(0, delta.days), hours=rng.randint(0, 23), minutes=rng.randint(0, 59), seconds=rng.randint(0, 59))

def generate(seed: int = 42):
    rng = random.Random(seed)

    candidates = []
    for i in range(1, 301):
        name = f"{rng.choice(FIRST)} {rng.choice(LAST)}"
        city = rng.choice(CITIES)
        is_fresh = rng.random() < 0.25
        if is_fresh:
            years_exp = rng.choice([0, 0, 0, 0.5, 1])
            n_skills = rng.choice([0, 1, 2])
        else:
            years_exp = round(rng.uniform(1, 10), 1)
            n_skills = rng.randint(2, 5)

        if n_skills == 0:
            raw_skills = ""
            skills_str = "No skills listed"
        else:
            chosen = rng.sample(ALL_CANONICAL, k=n_skills)
            messy = [rng.choice(SKILL_VARIANTS[s]) for s in chosen]
            raw_skills = "; ".join(messy)
            skills_str = ", ".join(chosen)

        level = "Fresher" if years_exp <= 1 else "Experienced Professional" if years_exp >= 5 else "Junior Professional"
        if rng.random() < 0.05:
            resume_text = "CV"
        elif n_skills == 0:
            resume_text = rng.choice(RESUME_TEMPLATES).format(name=name, level=level, exp=years_exp, skills="seeking opportunity", city=city)
        else:
            resume_text = rng.choice(RESUME_TEMPLATES).format(name=name, level=level, exp=years_exp, skills=skills_str, city=city)

        candidates.append({
            "candidate_id": f"C{i:03d}",
            "city": city,
            "years_exp": years_exp,
            "raw_skills": raw_skills,
            "resume_text": resume_text,
        })

    jobs = []
    for j in range(1, 61):
        req = rng.sample(ALL_CANONICAL, k=rng.randint(2, 3))
        remaining = [s for s in ALL_CANONICAL if s not in req]
        pref = rng.sample(remaining, k=rng.randint(1, 2))
        req_messy = "; ".join([rng.choice(SKILL_VARIANTS[s]) for s in req])
        pref_messy = "; ".join([rng.choice(SKILL_VARIANTS[s]) for s in pref])
        jobs.append({
            "job_id": f"J{j:03d}",
            "title": rng.choice(JOB_TITLES),
            "required_skills": req_messy,
            "preferred_skills": pref_messy,
            "created_at": _random_date(rng, START_DATE, END_DATE).strftime("%Y-%m-%d %H:%M:%S"),
        })
    jobs = sorted(jobs, key=lambda x: (x["created_at"], x["job_id"]))

    job_created_map = {j["job_id"]: datetime.strptime(j["created_at"], "%Y-%m-%d %H:%M:%S") for j in jobs}
    outcomes = []
    for _ in range(1200):
        cand = rng.choice(candidates)
        job = rng.choice(jobs)
        job_created = job_created_map[job["job_id"]]
        applied = job_created + timedelta(days=rng.randint(0, 30), hours=rng.randint(0, 23))
        if applied > END_DATE:
            applied = END_DATE - timedelta(days=rng.randint(0, 5))

        base_prob = 0.15
        if cand["years_exp"] >= 2:
            base_prob += 0.15
        if cand["years_exp"] == 0:
            base_prob -= 0.05
        cand_raw = str(cand["raw_skills"]).lower()
        job_raw = str(job["required_skills"]).lower()
        if any(w in cand_raw for w in ["python", "sql", "excel"] if w in job_raw):
            base_prob += 0.15

        outcomes.append({
            "candidate_id": cand["candidate_id"],
            "job_id": job["job_id"],
            "applied_at": applied.strftime("%Y-%m-%d %H:%M:%S"),
            "shortlisted": 1 if rng.random() < base_prob else 0,
        })
    outcomes = sorted(outcomes, key=lambda x: (x["applied_at"], x["candidate_id"], x["job_id"]))

    return candidates, jobs, outcomes

def write_jsonl(path: Path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        for row in rows:
            # sort_keys=True + ensure_ascii=False = identical bytes on any OS
            f.write(json.dumps(row, sort_keys=True, ensure_ascii=False) + "\n")

def main():
    parser = argparse.ArgumentParser(description="Generate deterministic synthetic data")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--out", type=str, default="data/synthetic")
    args = parser.parse_args()
    candidates, jobs, outcomes = generate(seed=args.seed)
    out = Path(args.out)
    write_jsonl(out / "candidates.jsonl", candidates)
    write_jsonl(out / "jobs.jsonl", jobs)
    write_jsonl(out / "outcomes.jsonl", outcomes)
    print(f"Done seed={args.seed} -> {out}/")
    print(f"Candidates: {len(candidates)} | Jobs: {len(jobs)} | Outcomes: {len(outcomes)}")

generate_dataset = generate

if __name__ == "__main__":
    main()