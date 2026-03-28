from prompts import zero_shot_prompt, few_shot_prompt, cot_prompt
from evaluator import evaluate

def run_all(task, llm_call):
    results = []
    
    for prompt_func in [zero_shot_prompt, few_shot_prompt, cot_prompt]:
        result = evaluate(prompt_func, task, llm_call)
        results.append(result)
    
    return results