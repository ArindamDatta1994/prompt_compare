import argparse
from runner import run_all
from llm_client import get_completion
from logger import save_to_csv


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--task", type=str, required=True)
    
    args = parser.parse_args()

    results = run_all(args.task, get_completion)

    for r in results:
        print("\n====================")
        print("Type:", r["prompt_type"])
        print("Time:", r["time_sec"], "sec")
        print("Response:\n", r["response"])

    save_to_csv(results)


if __name__ == "__main__":
    main()