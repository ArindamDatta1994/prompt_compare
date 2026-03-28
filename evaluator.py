import time

def evaluate(prompt_func, task, llm_call):
    start = time.perf_counter()
    
    prompt = prompt_func(task)
    response = llm_call(prompt)
    
    end = time.perf_counter()

    return {
        "prompt_type": prompt_func.__name__,
        "prompt": prompt,
        "response": response,
        "time_sec": round(end - start, 4)
    }