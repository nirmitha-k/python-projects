questions = [
    {
        "prompt":"Which is the largest continent in the world?",
        "options":["A. Africa" , "B. Asia" ,"C. North America" ,"D Europe"],
        "answer":"B"
    },
    {
        "prompt":"What is the capital of France?",
        "options":["A. London" , "B. Berlin" ,"C. Paris" ,"D. Madrid"],
        "answer":"C"
    },
    {
        "prompt":"Which country is known as the \"Land of the Rising Sun\"",
        "options":["A. China" , "B. Japan" ,"C. South Korea" ,"D. Thailand"],
        "answer":"B"
    },
    {
        "prompt":"What is the chemical symbol for water?",
        "options":["A. H2O" , "B. CO2" ,"C. O2" ,"D. NaCl"],
        "answer":"A"
    },
    {
        "prompt":"Which animal is the tallest in the world?",
        "options":["A. Elephant" , "B. Giraffe" ,"C. Ostrich" ,"D. Horse"],
        "answer":"B"
    }
]

def quiz(questions):
    score = 0
    for question in questions:
        print(question["prompt"])
        for option in question["options"]:
            print(option)
        answer = input("Enter your answer: ").upper()
        if answer == question["answer"]:
            print("correct answer!! < ^^ > \n")
            score+=1
        else:
            print("wrong answer < `-` > correct answer is",question["answer"],"\n")
    print(f"your score is {score} out of {len(questions)}")

quiz(questions)