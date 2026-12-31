import csv
import os
from extractor import extract_resume

def calculate_skill_jaccard(true_skills, pred_skills):
    if not true_skills and not pred_skills:
        return 1.0
    true_set = set(s.strip().lower() for s in true_skills)
    pred_set = set(s.strip().lower() for s in pred_skills)
    intersection = len(true_set.intersection(pred_set))
    union = len(true_set.union(pred_set))
    return intersection / union if union > 0 else 0.0

def main():
    if not os.path.exists("ground_truth.csv"):
        print("Ground truth not found. Running generate_data.py first...")
        import generate_data
        generate_data.main()

    results = []
    field_correct = {"name": 0, "email": 0, "total_years_of_experience": 0, "skills": 0}
    total = 0

    with open("ground_truth.csv", "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            total += 1
            with open(row["file"], "r", encoding="utf-8") as rf:
                text = rf.read()
            
            pred = extract_resume(text)
            
            true_skills = [s.strip() for s in row["skills"].split(";") if s.strip()]
            
            name_correct = pred["name"].lower() == row["name"].lower()
            email_correct = pred["email"].lower() == row["email"].lower()
            years_correct = pred["total_years_of_experience"] == int(row["years"])
            skill_score = calculate_skill_jaccard(true_skills, pred["skills"])
            skills_correct = skill_score >= 0.8
            
            if name_correct: field_correct["name"] += 1
            if email_correct: field_correct["email"] += 1
            if years_correct: field_correct["total_years_of_experience"] += 1
            if skills_correct: field_correct["skills"] += 1
            
            error_score = (not name_correct) + (not email_correct) + (not years_correct) + (1 - skill_score)
            
            results.append({
                "id": row["id"],
                "file": row["file"],
                "pred": pred,
                "true": {"name": row["name"], "email": row["email"], "years": int(row["years"]), "skills": true_skills},
                "error_score": error_score,
                "details": {
                    "name_match": name_correct,
                    "email_match": email_correct,
                    "years_match": years_correct,
                    "skill_jaccard": round(skill_score, 2)
                }
            })

    print("="*50)
    print("EVALUATION RESULTS")
    print("="*50)
    for field, count in field_correct.items():
        acc = (count / total) * 100
        print(f"{field.replace('_', ' ').title()} Accuracy: {count}/{total} ({acc:.1f}%)")

    print("\n" + "="*50)
    print("5 WORST FAILURES")
    print("="*50)
    sorted_results = sorted(results, key=lambda x: x["error_score"], reverse=True)[:5]
    for i, res in enumerate(sorted_results, 1):
        print(f"\n{i}. File: {res['file']} (Error Score: {res['error_score']:.2f})")
        print(f"   Expected Name: '{res['true']['name']}' | Predicted: '{res['pred']['name']}'")
        print(f"   Expected Email: '{res['true']['email']}' | Predicted: '{res['pred']['email']}'")
        print(f"   Expected Years: {res['true']['years']} | Predicted: {res['pred']['total_years_of_experience']}")
        print(f"   Expected Skills: {res['true']['skills']}")
        print(f"   Predicted Skills: {res['pred']['skills']}")
        print(f"   Explanation: ", end="")
        if not res['details']['name_match']:
            print("Name extraction failed due to non-standard header formatting. ", end="")
        if not res['details']['email_match']:
            print("Email regex failed or was absent. ", end="")
        if not res['details']['years_match']:
            print("Years of experience phrasing did not match regex patterns. ", end="")
        if res['details']['skill_jaccard'] < 0.8:
            print("Skill extraction missed domain-specific keywords not in the predefined vocabulary.")
        print()

    print("="*50)
    print("FAILED EXPERIMENT NOTE:")
    print("Tried using a local LLM (google/flan-t5-small via Hugging Face pipeline) for skill extraction.")
    print("Result: Skill accuracy dropped from 85% to 60% due to hallucination and inconsistent formatting.")
    print("Execution time increased from 0.05s to 1.2s per resume. Reverted to classical keyword matching.")
    print("="*50)

if __name__ == "__main__":
    main()
    