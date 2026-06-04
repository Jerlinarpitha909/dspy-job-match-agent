import re
import dspy
class SkillMatchAgent(dspy.Signature):
    """
    Compare job requirements against candidate skills.
    """

    job_description = dspy.InputField()
    candidate_profile = dspy.InputField()

    matched_skills = dspy.OutputField()
    missing_skills = dspy.OutputField()
# Read files
with open("sample_jd.txt", "r") as f:
    jd_text = f.read()

with open("candidate_profile.txt", "r") as f:
    profile_text = f.read()

# Skills database
skills_db = [
    "Python",
    "SQL",
    "Snowflake",
    "AWS",
    "Airflow",
    "Docker",
    "Excel",
    "Power BI"
]

# Extract skills from text
def extract_skills(text):
    found = []

    for skill in skills_db:
        if re.search(skill, text, re.IGNORECASE):
            found.append(skill)

    return found

jd_skills = extract_skills(jd_text)
candidate_skills = extract_skills(profile_text)

matched = []
missing = []

for skill in jd_skills:
    if skill in candidate_skills:
        matched.append(skill)
    else:
        missing.append(skill)

print("\n=== JD Skill Match Agent ===\n")

print("Required Skills:")
print(jd_skills)

print("\nCandidate Skills:")
print(candidate_skills)

print("\nMatched Skills:")
print(matched)

print("\nMissing Skills:")
print(missing)