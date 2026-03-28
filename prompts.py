def zero_shot_prompt(task):
    return f"{task}"


def few_shot_prompt(task):
    return f"""
Q: What is 2+2?
A: 4

Q: What is 3+5?
A: 8

Now answer:
Q: {task}
A:
"""


def cot_prompt(task):
    return f"""
Solve step by step:

Question: {task}

Let's think step by step:
"""