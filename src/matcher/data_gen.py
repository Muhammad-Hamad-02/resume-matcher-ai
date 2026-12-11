"""Seeded synthetic data generator: candidates, jobs and application outcomes."""
import json
import random
from datetime import datetime, timedelta
from pathlib import Path

SEED = 42
START = datetime(2026, 1, 1)  # fixed date, never datetime.now()
DAYS = 181  # 6 months: 1 Jan to 30 Jun 2026

CITIES = ["Lahore", "Karachi", "Islamabad", "Rawalpindi", "Faisalabad", "Multan", "Peshawar"]
SKILLS = {
    "Python": ["Python", "python ", "PYTHON"],
    "JavaScript": ["JavaScript", "javascript", "JS"],
    "Node.js": ["Node.js", "NodeJS", "node js"],
    "React": ["React", "ReactJS", "react "],
    "SQL": ["SQL", "sql", "MySQL"],
    "Machine Learning": ["Machine Learning", "ML", "machine learning"],
    "Docker": ["Docker", "docker "],
    "AWS": ["AWS", "aws", "Amazon Web Services"],
    "FastAPI": ["FastAPI", "fastapi", "Fast API"],
    "Git": ["Git", "git ", "GIT"],
}
NAMES = list(SKILLS)
TITLES = ["Backend Developer", "Frontend Developer", "Data Analyst", "ML Engineer", "DevOps Engineer"]


def make_candidates(rng, n=300):
    candidates, true_skills = [], {}
    for i in range(1, n + 1):
        cid = f"C{i:04d}"
        fresh = rng.random() < 0.25
        years = 0 if fresh else rng.randint(1, 10)
        skills = rng.sample(NAMES, rng.randint(0, 2) if fresh else rng.randint(2, 6))
        raw = [rng.choice(SKILLS[s]) for s in skills]
        level = "Fresh graduate" if fresh else f"{years} years of experience"
        listed = ", ".join(x.strip() for x in raw) or "no skills listed"
        true_skills[cid] = skills
        candidates.append({
            "candidate_id": cid,
            "city": rng.choice(CITIES),
            "years_exp": years,
            "raw_skills": raw,
            "resume_text": f"{level}. Skills: {listed}.",
        })
    return candidates, true_skills


def make_jobs(rng, n=60):
    jobs = []
    for i in range(1, n + 1):
        skills = rng.sample(NAMES, 5)
        created = START + timedelta(days=rng.randrange(DAYS - 30), hours=rng.randrange(24))
        jobs.append({
            "job_id": f"J{i:03d}",
            "title": rng.choice(TITLES),
            "required_skills": skills[:3],
            "preferred_skills": skills[3:],
            "created_at": created.isoformat(),
        })
    return jobs


def make_outcomes(rng, true_skills, jobs, n=1200):
    pairs = [(c, j) for c in true_skills for j in range(len(jobs))]
    end = START + timedelta(days=DAYS)
    outcomes = []
    for cid, j in rng.sample(pairs, n):  # no duplicate applications
        job = jobs[j]
        created = datetime.fromisoformat(job["created_at"])
        window = int((end - created).total_seconds())
        applied = created + timedelta(seconds=rng.randrange(window))
        match = len(set(true_skills[cid]) & set(job["required_skills"]))
        outcomes.append({
            "candidate_id": cid,
            "job_id": job["job_id"],
            "applied_at": applied.isoformat(),
            "shortlisted": int(rng.random() < 0.05 + 0.25 * match),
        })
    return outcomes


def write_jsonl(path, rows):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        for row in rows:
            f.write(json.dumps(row) + "\n")


def generate(out_dir, seed=SEED):
    rng = random.Random(seed)
    candidates, true_skills = make_candidates(rng)
    jobs = make_jobs(rng)
    outcomes = make_outcomes(rng, true_skills, jobs)

    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    data = {"candidates": candidates, "jobs": jobs, "outcomes": outcomes}
    for name, rows in data.items():
        write_jsonl(out / f"{name}.jsonl", rows)
    return {name: len(rows) for name, rows in data.items()}


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[2]
    print(generate(root / "data" / "synthetic"))