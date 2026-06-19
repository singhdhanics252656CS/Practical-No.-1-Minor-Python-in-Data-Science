def print_profile():
    border = "+" + "-"*50 + "+"
    content = [
        "I am Dhani Singh.",
        "My age is 18.",
        "I am a Computer Science student, currently",
         "in second year.",
        "I like CS because I am interested",
        "in software building and web building.",
        "I currently studyin MVLU College.",
        "Python for Data Science by Jyoti Mam."
    ]

    print(border)
    for line in content:
        print("| {:<48} |".format(line))
    print(border)

print_profile()
