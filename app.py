import re

def parse_resume(text):
    email = re.findall(r'[\w\.-]+@[\w\.-]+', text)
    phone = re.findall(r'\+?\d[\d -]{8,12}\d', text)

    skills_db = [
        "Python", "Java", "C++", "SQL",
        "Machine Learning", "Data Science",
        "HTML", "CSS", "JavaScript"
    ]

    skills = []

    for skill in skills_db:
        if skill.lower() in text.lower():
            skills.append(skill)

    result = {
        "Email": email[0] if email else "Not Found",
        "Phone": phone[0] if phone else "Not Found",
        "Skills": skills
    }

    return result


resume_text = """
John Doe
Email: john@example.com
Phone: 9876543210
Skills: Python, SQL, Machine Learning
"""

parsed = parse_resume(resume_text)

print(parsed)
