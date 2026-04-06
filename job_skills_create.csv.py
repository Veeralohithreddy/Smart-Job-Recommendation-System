import pandas as pd

data = [
    # ---------------- DATA SCIENCE ----------------
    {"preferred_label": "python", "alt_labels": "['py']", "domain": "Data Science", "sub_domain": "Programming", "suitable_roles": "Data Scientist"},
    {"preferred_label": "machine learning", "alt_labels": "['ml','ai ml']", "domain": "Data Science", "sub_domain": "ML", "suitable_roles": "Data Scientist"},
    {"preferred_label": "sql", "alt_labels": "['database']", "domain": "Data Science", "sub_domain": "Database", "suitable_roles": "Data Analyst"},
    {"preferred_label": "pandas", "alt_labels": "[]", "domain": "Data Science", "sub_domain": "Data Analysis", "suitable_roles": "Data Analyst"},
    {"preferred_label": "numpy", "alt_labels": "[]", "domain": "Data Science", "sub_domain": "Data Analysis", "suitable_roles": "Data Scientist"},

    # ---------------- WEB DEVELOPMENT ----------------
    {"preferred_label": "html", "alt_labels": "['markup']", "domain": "Web Development", "sub_domain": "Frontend", "suitable_roles": "Frontend Developer"},
    {"preferred_label": "css", "alt_labels": "['styles']", "domain": "Web Development", "sub_domain": "Frontend", "suitable_roles": "Frontend Developer"},
    {"preferred_label": "javascript", "alt_labels": "['js']", "domain": "Web Development", "sub_domain": "Frontend", "suitable_roles": "Frontend Developer"},
    {"preferred_label": "react", "alt_labels": "['reactjs']", "domain": "Web Development", "sub_domain": "Frontend", "suitable_roles": "Frontend Developer"},
    {"preferred_label": "node.js", "alt_labels": "['node']", "domain": "Web Development", "sub_domain": "Backend", "suitable_roles": "Backend Developer"},

    # ---------------- MOBILE DEVELOPMENT ----------------
    {"preferred_label": "java", "alt_labels": "[]", "domain": "Mobile Development", "sub_domain": "Android", "suitable_roles": "Android Developer"},
    {"preferred_label": "kotlin", "alt_labels": "[]", "domain": "Mobile Development", "sub_domain": "Android", "suitable_roles": "Android Developer"},
    {"preferred_label": "android studio", "alt_labels": "[]", "domain": "Mobile Development", "sub_domain": "Tools", "suitable_roles": "Android Developer"},

    # ---------------- CLOUD ----------------
    {"preferred_label": "aws", "alt_labels": "[]", "domain": "Cloud Computing", "sub_domain": "Cloud", "suitable_roles": "Cloud Engineer"},
    {"preferred_label": "docker", "alt_labels": "[]", "domain": "Cloud Computing", "sub_domain": "DevOps", "suitable_roles": "DevOps Engineer"},
    {"preferred_label": "kubernetes", "alt_labels": "['k8s']", "domain": "Cloud Computing", "sub_domain": "DevOps", "suitable_roles": "DevOps Engineer"},

    # ---------------- CYBER SECURITY ----------------
    {"preferred_label": "networking", "alt_labels": "[]", "domain": "Cyber Security", "sub_domain": "Network", "suitable_roles": "Security Analyst"},
    {"preferred_label": "ethical hacking", "alt_labels": "[]", "domain": "Cyber Security", "sub_domain": "Security", "suitable_roles": "Ethical Hacker"},

    # ---------------- GENERAL ----------------
    {"preferred_label": "git", "alt_labels": "[]", "domain": "General", "sub_domain": "Tools", "suitable_roles": "Software Engineer"},
    {"preferred_label": "linux", "alt_labels": "[]", "domain": "General", "sub_domain": "OS", "suitable_roles": "System Engineer"},
]


df = pd.DataFrame(data)
df.to_csv("skills_job_match.csv", index=False)
print("✅ CSV file 'skills_job_match.csv' created successfully!")
