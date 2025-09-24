from crew import CrewBuilder

if __name__ == "__main__":
    field = "Make tech fun again"
    skill_set = {
    "Programming Languages": ["Python", "Java", "JavaScript", "C",],
    "AI & Automation": ["CrewAI", "PlayWright"],
    "Web Development": ["HTML", "CSS", "JavaScript", "Next.js", "React.js", "Node.js", "Express.js", "Prisma"],
    "college courses" : ["os", "DBMS", "Data Structures" , "Desing and Analysis of Algorithms"],
    "others" : "excite to use  new AI tools "

    # "Cloud & DevOps": ["AWS (EC2, RDS, S3, IAM, CodeDeploy, CodePipeline)", "CI/CD", "Nginx", "SSL (HTTPS)", "Git"],
    # "IoT & Embedded Systems": ["Arduino", "ESP8266", "ESP32", "Raspberry Pi", "Sensors"],
    # "Tools & IDEs": ["VS Code", "Poetry", "Anaconda", "PyCharm", "GitHub", "Bash", "LaTeX"]
}

    
    crew = CrewBuilder().build(field=field, skill_set=skill_set)
    result = crew.kickoff()
    print("\nFinal Result:\n")
    print(result)