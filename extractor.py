import re
import json
from typing import Dict, List, Any

class ResumeExtractor:
    def __init__(self):
        # Predefined tech skills vocabulary for classical ML (keyword matching)
        self.known_skills = {
            "python", "java", "javascript", "typescript", "c++", "c#", "ruby", "go", "rust",
            "sql", "mongodb", "postgresql", "redis", "aws", "azure", "gcp", "docker", "kubernetes",
            "react", "angular", "vue", "node.js", "django", "flask", "fastapi", "spring",
            "machine learning", "deep learning", "nlp", "computer vision", "git", "linux", "bash"
        }

    def extract(self, text: str) -> Dict[str, Any]:
        text_lower = text.lower()
        
        # 1. Email: Regex (highly reliable)
        email_match = re.search(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', text)
        email = email_match.group(0) if email_match else ""

        # 2. Name: Heuristic (First line that is title-cased, >2 chars, not containing generic resume words)
        lines = [line.strip() for line in text.split('\n') if line.strip()]
        name = ""
        for line in lines[:5]: # Check top 5 lines
            if re.match(r'^[A-Z][a-z]+(?:\s+[A-Z][a-z]+)+$', line) and len(line) < 40:
                if not any(word in line.lower() for word in ["resume", "curriculum", "contact"]):
                    name = line
                    break
        if not name and lines:
            name = lines[0] # Fallback

        # 3. Total Years of Experience: Regex targeting common patterns
        # Matches "5 years", "7+ years", "over 10 years of experience"
        year_matches = re.findall(r'(\d+)\+?\s*(?:years|yrs)\s*(?:of\s*)?(?:experience)?', text_lower)
        if year_matches:
            # Take the maximum number found to handle "5 years in X, 2 years in Y"
            years_of_experience = max(int(y) for y in year_matches)
        else:
            years_of_experience = 0

        # 4. Skills: Classical ML approach (Keyword matching against known vocabulary)
        # Extract words from the text that match our known skills list
        found_skills = set()
        words = re.findall(r'\b\w+(?:\s+\w+)*\b', text_lower)
        for skill in self.known_skills:
            if skill in text_lower:
                found_skills.add(skill)
        
        # Also try to extract inline skills after common headers
        skill_section = re.search(r'(?:skills|technologies|stack|expertise)[:\s\-]*(.*?)(?=\n\s*\n|experience|education|projects|$)', text, re.IGNORECASE | re.DOTALL)
        if skill_section:
            section_text = skill_section.group(1)
            # Split by comma, newline, or bullet points
            raw_skills = re.split(r',|\n|\*', section_text)
            for raw in raw_skills:
                cleaned = raw.strip().lower()
                if cleaned in self.known_skills:
                    found_skills.add(cleaned)

        return {
            "name": name,
            "email": email,
            "total_years_of_experience": years_of_experience,
            "skills": sorted(list(found_skills))
        }

def extract_resume(text: str) -> Dict[str, Any]:
    extractor = ResumeExtractor()
    return extractor.extract(text)