import os
import pandas as pd
from services.ecs_pipeline import PipelineRunner

def progress_logger(step, status, **kwargs):
    """Prints what the pipeline is doing in real-time."""
    color = "\033[1;34m" if status == "started" else "\033[1;32m"
    reset = "\033[0m"
    print(f"{color}[{step.upper()}]{reset} {status} {kwargs if kwargs else ''}")

if __name__ == "__main__":
    # 1. Point to your Excel file from the screenshot
    file_path = "services/classified_alerts1.csv" 
    
    if not os.path.exists(file_path):
        print(f"😤 Error: {file_path} not found! Check your file path.")
        exit(1)

    print(f"😤 Initializing ECS Pipeline for {file_path}...")
    
    # 2. Read the file RAW (Bypass Pandas to avoid tokenizing errors)
    try:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
        print(f"📊 Raw content loaded ({len(content)} bytes). Snippet: {content[:100]}...")
    except Exception as e:
        print(f"😤 Error reading raw file: {e}")
        exit(1)

    # 3. Setup the Runner
    runner = PipelineRunner()

    # 4. RUN THE MACHINE
    print("🚀 Firing the LangGraph Engine...")
    try:
        results = runner.run(content, progress_callback=progress_logger)
        
        if results["success"]:
            print(f"\n💙 TOTAL WAR SUCCESS!")
            print(f"Processed: {results['records_processed']} records")
            print(f"Inserted to ES: {results['inserted']}")
        else:
            print(f"❌ Pipeline failed: {results.get('error')}")
            
    except Exception as e:
        print(f"😤 Something broke: {e}")
        print("💡 Hint: Is Elasticsearch running? Check port 9200!")
