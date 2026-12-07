import asyncio
import sys
from agent import run_agent

if __name__ == "__main__":
    prompt = " ".join(sys.argv[1:]) or input("SalesPilot request: ")
    answer, files = asyncio.run(run_agent(prompt))
    print(answer)
    for file in files: print("Generated:",file)
