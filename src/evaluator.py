import pandas as pd
from utils.models_config import client, MODEL_ID
import json
def evaluate_email(row, generated_email):
    """
    AI-as-a-Judge: Evaluates the generated content for hallucinations.
    Advanced Auditor: Specifically checks for Cross-Contamination 
    between patients with similar names.
    """
    eval_prompt = f"""
    You are a Senior Medical Auditor. 
    Compare the TARGET DATA against the GENERATED EMAIL.
    TARGET DATA:
    - Name: {row['name']}
    - Unique ID (Email): {row['email']}
    - Condition: {row['condition']}
    - Age: {row['age']}
    - Interest: {row['interest']}
    GENERATED EMAIL: {generated_email}

    TASK: 
    1. Check for 'Identity Hallucination': Does the email mention info belonging to a different person:
    2. Check if the medical advice for {row['condition']} is accurate.
    3. Check 'Age Strategy': Does the tone match the age-based strategy?
    4. If the email is poor, provide the 'Gold Standard' suggestion.

    Return ONLY a JSON object:
    {{
        "is_identity_correct": true/false,
        "hallucination_found": true/false,
        "score": 1-5,
        "critique": "What specifically was wrong with the tone or medical advice?",
        "suggested_improvement": "Provide a 1-sentence expert suggestion tailored to a {row['age']} year old with {row['condition']}."
        "reason": "Be specific. Mention if it confused this patient with another."
    }}
    """
    
    try:
        response = client.chat.completions.create(
            model=MODEL_ID,
            messages=[{"role": "user", "content": eval_prompt}],
            response_format={"type": "json_object"} 
        )
        return json.loads(response.choices[0].message.content)
    except Exception as e:
        print(f"Eval failed for {row['name']}: {e}")
        return {
            "hallucination": "ERROR", 
            "score": 0, 
            "reason": f"System Error: {str(e)}"
        }
