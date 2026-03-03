from models_config import client, MODEL_ID

try:
    completion = client.chat.completions.create(
        model=MODEL_ID,
        messages=[{"role": "user", "content": "Say hello!"}]
    )
    print("✅ Connection Fixed! AI says:", completion.choices[0].message.content)
except Exception as e:
    print("❌ Connection still failing:", e)