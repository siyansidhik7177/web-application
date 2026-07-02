import os
from pathlib import Path

from groq import Groq
from dotenv import load_dotenv

# ---------------------------------
# Load .env from project root
# ---------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

dotenv_path = BASE_DIR / ".env"

print("=" * 60)
print("PROJECT ROOT :", BASE_DIR)
print("DOTENV PATH  :", dotenv_path)
print("DOTENV FOUND :", dotenv_path.exists())

load_dotenv(dotenv_path)

api_key = os.getenv("GROQ_API_KEY")

print("API KEY      :", api_key)
print("=" * 60)

# ---------------------------------
# Check API Key
# ---------------------------------

if not api_key:
    raise Exception(
        "\n\nGROQ_API_KEY not found!\n"
        "Check your .env file location and variable name.\n"
    )

# ---------------------------------
# Initialize Groq Client
# ---------------------------------

client = Groq(
    api_key=api_key
)


# ---------------------------------
# Generate AI Email
# ---------------------------------

def generate_email(applicant_name, email_type, company, role, recruiter, notes):

    prompt = f"""
You are an expert HR email writer.

Generate a professional email.

Applicant Name:
{applicant_name}hyuj8

Email Type:
{email_type}

Company:
{company}

Role:
{role}

Recruiter:
{recruiter}

Additional Notes:
{notes}

Instructions:
- Add a suitable subject.
- Professional greeting.
- Clear and concise.
- Express enthusiasm.
- End professionally.
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.7,
    )

    return response.choices[0].message.content