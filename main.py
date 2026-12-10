# Advanced Career AI (Hackathon Level)

careers = {
    "Software Developer": {
        "skills": ["python", "programming", "coding", "java", "c++", "algorithms"],
        "roadmap": [
            "Master one programming language",
            "Learn Data Structures & Algorithms",
            "Build 3 real-world projects",
            "Learn Git & GitHub",
            "Apply for internships"
        ]
    },
    "Data Scientist": {
        "skills": ["math", "statistics", "python", "machine learning", "data", "analysis"],
        "roadmap": [
            "Learn Python + Pandas",
            "Study Statistics deeply",
            "Learn Machine Learning basics",
            "Work on Kaggle datasets",
            "Build ML portfolio"
        ]
    },
    "UI/UX Designer": {
        "skills": ["design", "figma", "creativity", "photoshop", "ui", "ux"],
        "roadmap": [
            "Learn Figma professionally",
            "Study UX principles",
            "Create 5 design projects",
            "Build online portfolio",
            "Apply for design internships"
        ]
    },
    "Cybersecurity Analyst": {
        "skills": ["network", "security", "hacking", "linux", "cyber"],
        "roadmap": [
            "Learn Networking basics",
            "Study Linux",
            "Understand Ethical Hacking",
            "Practice on TryHackMe",
            "Get Security Certifications"
        ]
    }
}


def analyze_user(skills_input):
    skills_input = skills_input.lower().split(",")
    skills_input = [skill.strip() for skill in skills_input]

    scores = {}

    for career, details in careers.items():
        score = 0
        for skill in skills_input:
            if skill in details["skills"]:
                score += 1
        scores[career] = score

    return scores


def rank_careers(scores):
    sorted_careers = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    return sorted_careers


def confidence_score(score, total_skills):
    if total_skills == 0:
        return 0
    return round((score / total_skills) * 100)


def main():
    print("🚀 Welcome to Career AI Pro")
    print("Enter your skills (comma separated)")
    user_input = input("Your Skills: ")

    scores = analyze_user(user_input)
    ranked = rank_careers(scores)

    print("\n🎯 Top Career Matches:\n")

    for career, score in ranked[:3]:
        confidence = confidence_score(score, len(user_input.split(",")))
        print(f"{career} — Match Score: {confidence}%")

    best_career = ranked[0][0]

    print(f"\n📈 Personalized Roadmap for {best_career}:\n")
    for step in careers[best_career]["roadmap"]:
        print("-", step)


if __name__ == "__main__":
    main()