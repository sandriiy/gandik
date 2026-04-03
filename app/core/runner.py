from app.core.workflow import GandikWorkflow

def run_once() -> dict:
    workflow = GandikWorkflow()
    return workflow.run()

if __name__ == "__main__":
    result = run_once()
    print(result)