import os 

def simulate_send(recipient_email, content):
    """Simulates sending an email by saving it to a local 'sent' folder."""
    folder = "data/sent_emails"
    os.makedirs(folder, exist_ok = True)

    filename = f"{folder}/{recipient_email.replace('@','_')}.txt"
    with open(filename, "w") as f:
        f.write(content)
        print(f"Simulated email sent to: {recipient_email}")

if __name__ == "__main__":
    # Test with mock data
    sample_email = "patient_001@example.com"
    sample_content = "Subject: Your Health Plan\n\nHello, please find your personalized plan..."
    
    simulate_send(sample_email, sample_content)
