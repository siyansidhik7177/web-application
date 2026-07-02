import os
import json

from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def analyze_resume(parsed_resume):

    prompt = f"""
You are an expert ATS Resume Analyzer.

Analyze the following resume.

Resume Data:

{json.dumps(parsed_resume, indent=4)}

Return ONLY valid JSON.

Format:

{{
    "ats_score": 90,

    "summary":"",

    "strengths":[
        "",
        "",
        ""
    ],

    "weaknesses":[
        "",
        "",
        ""
    ],

    "missing_skills":[
        "",
        ""
    ],

    "suggestions":[
        "",
        "",
        ""
    ],

    "recommended_roles":[
        "",
        "",
        ""
    ]
}}
"""

    response = client.chat.completions.create(

        model="llama-3.3-70b-versatile",

        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],

        temperature=0.2

    )

    result = response.choices[0].message.content.strip()

    result = result.replace("```json", "")
    result = result.replace("```", "")
    result = result.strip()

    return json.loads(result)