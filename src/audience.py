import pandas as pd
from faker import Faker

fake = Faker()

def create_mock_audience(count = 10):
    """Creates a diverse patients list."""
    data = []
    seen_emails = set() # Track unique emails
    conditions = ["diabetes","Heart Disease","General Fitness"]
    interests = ["NUtrition", "High-Intensity workout","Yoga"]

    for _ in range(count):
        name = fake.name()
        name_parts = name.split()
        first_name = name_parts[0].lower()
        last_name = name_parts[-1].lower()
        random_suffix = fake.random_int(min=10, max=99)
        custom_email = f"{first_name}_{last_name}_{random_suffix}_fake@{fake.free_email_domain()}"
        if custom_email in seen_emails:
            continue # Email already exists, skip and try again
        seen_emails.add(custom_email)
        age = fake.random_int(min=20, max=85)
        data.append({
            "name": name,
            "email": custom_email,
            "age": age,
            "condition": fake.random_element(conditions),
            "interest": fake.random_element(interests) 
        })
    df = pd.DataFrame(data)
    df.to_csv("data/audience.csv",index = False)
    print(f" Success: Generated {len(df)} records with unique email addresses.")
    return df

if __name__ == "__main__":
    audience = create_mock_audience()
    print("Audience CSV Created")
