import pandas as pd
import time
import os
from audience import create_mock_audience
from generator import generate_content, simulate_send
from evaluator import evaluate_email

def run_campaign():
    print("📊 Creating mock audience...")
    create_mock_audience(10)
    #Load the data
    audience_df = pd.read_csv("data/audience.csv")
    total_expected = len(audience_df)
    results = []

    #Check Physical files in the sink
    sent_folder = "data/sent_emails"
    os.makedirs(sent_folder, exist_ok=True)

    

    #Process each patient
    for index, row in audience_df.iterrows():
        # Re-create the filename based on the simulator logic
        safe_email = row['email'].replace('@', '_')
        filename = f"{safe_email}.txt"
        file_path = os.path.join(sent_folder, filename)

        print(f"Processing {row['name']}...")

        #Generate content via AI
        email_body = generate_content(row)

        time.sleep(2)

        #Send it via your simulator
        simulate_send(row['email'],email_body)

        # Step 2: Evaluate
        print(f"Evaluating...")
        report = evaluate_email(row, email_body)
        
        # DEBUG: Check if the report actually has data
        print(f"Report received: {report}")

        # Step 3: Append (Ensure keys match exactly!)
        results.append({
            "name": row['name'],
            "age": row['age'],
            "email": row['email'],
            "condition": row['condition'],
            "score": report.get("score"),
            "hallucination": report.get("hallucination_found"),
            "expert_suggestion": report.get("suggested_improvement"), # New Column!
            "critique": report.get("critique") # New Column!
        })
    # Step 4: Final Save (Check if results list is actually full)
    print(f"📝 Final Results count: {len(results)}")
    if len(results) > 0:
        eval_df = pd.DataFrame(results)
        eval_df.to_csv("data/evaluation_report.csv", index=False)
        print("💾 saved to data/evaluation_report.csv")
    else:
        print("No results to save!")


if __name__ == "__main__":
    run_campaign()

