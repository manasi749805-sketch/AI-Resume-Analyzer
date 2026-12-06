


from pypdf import PdfReader

skills = [
    "Python", "Java", "HTML", "CSS",
    "SQL", "Git", "JavaScript", "C++"
]

pdf_path = input("Enter PDF resume file path: ")

reader = PdfReader(pdf_path)

resume = ""

for page in reader.pages:
    resume += page.extract_text() or ""

resume = resume.lower()

found_skills = []
missing_skills = []

for skill in skills:
    if skill.lower() in resume:
        found_skills.append(skill)
    else:
        missing_skills.append(skill)

percentage = (len(found_skills) / len(skills)) * 100

print("\n===== AI RESUME ANALYZER =====")

print("\nSkills Found:")
for skill in found_skills:
    print("✔", skill)

print("\nMissing Skills:")
for skill in missing_skills:
    print("✘", skill)

print("\nMatch Percentage:", round(percentage, 2), "%")
