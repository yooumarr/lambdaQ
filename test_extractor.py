from extractor import extract_resume

def test_email_extraction():
    text = "Contact me at test.user@domain.com for details."
    result = extract_resume(text)
    assert result["email"] == "test.user@domain.com"

def test_years_extraction():
    text = "I have 5 years of experience in software engineering."
    result = extract_resume(text)
    assert result["total_years_of_experience"] == 5

def test_skills_extraction():
    text = "Skills: Python, Docker, AWS"
    result = extract_resume(text)
    assert "python" in result["skills"]
    assert "docker" in result["skills"]
    assert "aws" in result["skills"]

def test_name_extraction():
    text = "John Doe\njohn@example.com\n5 years experience"
    result = extract_resume(text)
    assert result["name"] == "John Doe"