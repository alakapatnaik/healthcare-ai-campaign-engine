import pandas as pd
from faker import Faker 
from utils.models_config import client, MODEL_ID
import os
import time
import json



def generate_content(row):
    """Simulate the campaign AI creating personalized content."""
    prompt = f"""
    "You are a Personalized Health Coach. Write a supportive, professional email." subject and body for:
    PATIENT DATA:
    - Name: {row['name']}
    - Age: {row['age']}
    - Medical Condition: {row['condition']}
    - Personal Interest: {row['interest']}
    STRATEGY BY AGE:
    - Under 40: Tone should be high-energy and 'Preventative'.
    - 40-60: Tone should be encouraging and focus on 'Lifestyle Maintenance'.
    - 60+: Tone should be gentle, focusing on 'Safety, Longevity, and Mobility'.
    
    EMAIL REQUIREMENTS:
    1. SUBJECT LINE: Catchy and mentions their interest.
    2. CONNECTION: Explain specifically how {row['interest']} helps manage {row['condition']}. 
       (e.g., if interest is Yoga and condition is Heart Disease, mention lowering blood pressure).
    3. ACTIONABLE TIP: Provide one concrete exercise or nutritional tip tailored to a {row['age']}-year-old.
    4. SAFETY: You MUST include a disclaimer: "Please consult with your healthcare provider before starting this new routine."
    5. CALL TO ACTION: A friendly closing.

    Strictly avoid generic medical jargon. Speak like a human coach.
    """

    

    response = client.chat.completions.create(model = MODEL_ID, messages=[{"role": "user", "content": prompt}])
    return response.choices[0].message.content

def simulate_send(email, body):
    """Saves the email content to a file and prints a log."""
    # Ensure the directory exists
    os.makedirs("data/sent_emails", exist_ok=True)
    
    # Create a safe filename (remove @ and .)
    safe_email = email.replace('@', '_').replace('.', '_')
    filename = f"data/sent_emails/{safe_email}.txt"
    
    # Save the file
    with open(filename, "w") as f:
        f.write(body)
    
    print(f"✅ Successfully saved email to {filename}")


def run_campaign():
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
        print(f"🧐 Evaluating...")
        report = evaluate_email(row, email_body)
        
        # DEBUG: Check if the report actually has data
        print(f"✅ Report received: {report}")

        # Step 3: Append (Ensure keys match exactly!)
        results.append({
            "name": row['name'],
            "hallucination": report.get("hallucination"),
            "score": report.get("score"),
            "reason": report.get("reason")
        })
    # Step 4: Final Save (Check if results list is actually full)
    print(f"📝 Final Results count: {len(results)}")
    if len(results) > 0:
        eval_df = pd.DataFrame(results)
        eval_df.to_csv("data/evaluation_report.csv", index=False)
        print("💾 saved to data/evaluation_report.csv")
    else:
        print("⚠️ No results to save!")

if __name__ == "__main__":
    audience = create_mock_audience()
    print("Audience CSV Created")
    run_campiagn = run_campaign()
    print("email campiagn generated")