import os
import csv

# 20 Synthetic plain-text resumes
RESUMES = [
    {
        "id": 1,
        "text": "John Doe\njohn.doe@email.com\n\n5 years of experience in software development.\nSkills: Python, Java, SQL, AWS",
        "name": "John Doe",
        "email": "john.doe@email.com",
        "years": 5,
        "skills": "python;java;sql;aws"
    },
    {
        "id": 2,
        "text": "Contact: Jane Smith | jane.smith@work.net\nExperience: Over 7 years in data science.\nTechnologies: Python, Machine Learning, NLP, PostgreSQL",
        "name": "Jane Smith",
        "email": "jane.smith@work.net",
        "years": 7,
        "skills": "python;machine learning;nlp;postgresql"
    },
    {
        "id": 3,
        "text": "RESUME\nMichael Chen\nm.chen88@domain.org\nWorked for 3 years as a frontend developer.\nStack: JavaScript, React, Node.js, Git",
        "name": "Michael Chen",
        "email": "m.chen88@domain.org",
        "years": 3,
        "skills": "javascript;react;node.js;git"
    },
    {
        "id": 4,
        "text": "Sarah Johnson\nsarah.j@tech.io\n10+ years of experience leading engineering teams.\nExpertise: C++, Linux, Docker, Kubernetes",
        "name": "Sarah Johnson",
        "email": "sarah.j@tech.io",
        "years": 10,
        "skills": "c++;linux;docker;kubernetes"
    },
    {
        "id": 5,
        "text": "David Kim\nEmail: david.kim@startup.com\n2 yrs experience in backend engineering.\nSkills: Go, Rust, MongoDB, Redis",
        "name": "David Kim",
        "email": "david.kim@startup.com",
        "years": 2,
        "skills": "go;rust;mongodb;redis"
    },
    {
        "id": 6,
        "text": "Emily Davis\nemily.davis@corp.com\nExperience: 4 years building web applications.\nTechnologies: TypeScript, Angular, Azure, SQL",
        "name": "Emily Davis",
        "email": "emily.davis@corp.com",
        "years": 4,
        "skills": "typescript;angular;azure;sql"
    },
    {
        "id": 7,
        "text": "Robert Wilson\nrwilson@netmail.com\n6 years of experience in DevOps.\nSkills: AWS, GCP, Docker, Bash, Python",
        "name": "Robert Wilson",
        "email": "rwilson@netmail.com",
        "years": 6,
        "skills": "aws;gcp;docker;bash;python"
    },
    {
        "id": 8,
        "text": "Name: Lisa Anderson\nlisa.anderson@dev.co\n1 year of experience as a junior developer.\nStack: Python, Django, Git, Linux",
        "name": "Lisa Anderson",
        "email": "lisa.anderson@dev.co",
        "years": 1,
        "skills": "python;django;git;linux"
    },
    {
        "id": 9,
        "text": "James Taylor\njtaylor@ml-lab.edu\n8 years experience in artificial intelligence.\nExpertise: Machine Learning, Deep Learning, Python, C++",
        "name": "James Taylor",
        "email": "jtaylor@ml-lab.edu",
        "years": 8,
        "skills": "machine learning;deep learning;python;c++"
    },
    {
        "id": 10,
        "text": "Maria Garcia\nmaria.g@webdev.com\n3 years of experience in full stack development.\nSkills: JavaScript, Node.js, React, MongoDB",
        "name": "Maria Garcia",
        "email": "maria.g@webdev.com",
        "years": 3,
        "skills": "javascript;node.js;react;mongodb"
    },
    {
        "id": 11,
        "text": "William Brown\nwill.brown@enterprise.com\n12 years of experience in enterprise architecture.\nTechnologies: Java, C#, SQL, Azure, Kubernetes",
        "name": "William Brown",
        "email": "will.brown@enterprise.com",
        "years": 12,
        "skills": "java;c#;sql;azure;kubernetes"
    },
    {
        "id": 12,
        "text": "Jennifer Lee\njlee@data-science.org\n5 years experience in data engineering.\nStack: Python, SQL, AWS, Docker",
        "name": "Jennifer Lee",
        "email": "jlee@data-science.org",
        "years": 5,
        "skills": "python;sql;aws;docker"
    },
    {
        "id": 13,
        "text": "Thomas Martinez\nt.martinez@cloud.net\n4 yrs experience in cloud infrastructure.\nSkills: GCP, Linux, Bash, Python",
        "name": "Thomas Martinez",
        "email": "t.martinez@cloud.net",
        "years": 4,
        "skills": "gcp;linux;bash;python"
    },
    {
        "id": 14,
        "text": "Amanda White\nawhite@frontend.io\n2 years of experience building user interfaces.\nTechnologies: JavaScript, React, TypeScript, Git",
        "name": "Amanda White",
        "email": "awhite@frontend.io",
        "years": 2,
        "skills": "javascript;react;typescript;git"
    },
    {
        "id": 15,
        "text": "Christopher Harris\ncharris@backend.com\n7 years experience in distributed systems.\nExpertise: Go, Rust, Redis, Kubernetes",
        "name": "Christopher Harris",
        "email": "charris@backend.com",
        "years": 7,
        "skills": "go;rust;redis;kubernetes"
    },
    {
        "id": 16,
        "text": "Jessica Clark\njclark@mobile.dev\n3 years of experience in mobile development.\nSkills: Java, C++, Python, Git",
        "name": "Jessica Clark",
        "email": "jclark@mobile.dev",
        "years": 3,
        "skills": "java;c++;python;git"
    },
    {
        "id": 17,
        "text": "Daniel Lewis\ndlewis@security.com\n9 years experience in cybersecurity.\nStack: Python, Linux, Bash, SQL",
        "name": "Daniel Lewis",
        "email": "dlewis@security.com",
        "years": 9,
        "skills": "python;linux;bash;sql"
    },
    {
        "id": 18,
        "text": "Matthew Walker\nmwalker@ai-startup.io\n1 year experience in computer vision.\nTechnologies: Python, Deep Learning, C++, Linux",
        "name": "Matthew Walker",
        "email": "mwalker@ai-startup.io",
        "years": 1,
        "skills": "python;deep learning;c++;linux"
    },
    {
        "id": 19,
        "text": "Ashley Hall\nahall@database.com\n6 years of experience in database administration.\nSkills: SQL, PostgreSQL, MongoDB, Redis",
        "name": "Ashley Hall",
        "email": "ahall@database.com",
        "years": 6,
        "skills": "sql;postgresql;mongodb;redis"
    },
    {
        "id": 20,
        "text": "Joshua Allen\njallen@devops.net\n5+ years experience in site reliability engineering.\nExpertise: AWS, Docker, Kubernetes, Python, Bash",
        "name": "Joshua Allen",
        "email": "jallen@devops.net",
        "years": 5,
        "skills": "aws;docker;kubernetes;python;bash"
    }
]

def main():
    os.makedirs("resumes", exist_ok=True)
    
    # Write each resume as a plain .txt file
    for item in RESUMES:
        filepath = f"resumes/resume_{item['id']}.txt"
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(item["text"])
    
    # Write ground truth as a plain CSV (no JSON anywhere)
    with open("ground_truth.csv", "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["id", "file", "name", "email", "years", "skills"])
        for item in RESUMES:
            writer.writerow([
                item["id"],
                f"resumes/resume_{item['id']}.txt",
                item["name"],
                item["email"],
                item["years"],
                item["skills"]  # semicolon-separated for CSV safety
            ])
    
    print("Generated 20 plain-text resumes in resumes/ and ground_truth.csv")

if __name__ == "__main__":
    main()