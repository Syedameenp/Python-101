from question import question

questions_prompts = [
    "What is the color of Apple\n(a)Red\n (b)Yellow\n (c)Green\n (d)Orange\n\n",
    "What is the color of Banana\n(a)Red\n (b)Yellow\n (c)Green\n (d)Orange\n\n",
    "What is the color of Orange\n(a)Red\n (b)Yellow\n (c)Green\n (d)Orange\n\n",
    "What is the color of Mango\n(a)Red\n (b)Yellow\n (c)Green\n (d)Orange\n\n"
]

print (questions_prompts)

question_1 = [
    question(questions_prompts[0], "a"),
    question(questions_prompts[1], "b"),
    question(questions_prompts[2], "d"),
    question(questions_prompts[3], "b"),
]

def run_test(quiz):
    score = 0
    for question in quiz:
        answer = input(question.prompt)
        if answer == question.answer:
            score += 1
    print("You got " + str(score) + "/" + str(len(quiz)) + " correct")

run_test(question_1)