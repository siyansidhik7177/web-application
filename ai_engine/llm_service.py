def ask_groq(message, history):


    messages = [

        {
            "role": "system",
            "content":
            """
            You are an AI Career Assistant.

            Help users with:
            Resume
            Interview preparation
            Job search
            Career guidance

            Remember previous conversation context.
            """
        }

    ]


    for chat in history:

        messages.append(

            {
                "role":"user",
                "content":chat.message
            }

        )

        messages.append(

            {
                "role":"assistant",
                "content":chat.response
            }

        )


    messages.append(

        {
            "role":"user",
            "content":message
        }

    )


    response = client.chat.completions.create(

        model="llama-3.1-8b-instant",

        messages=messages

    )


    return response.choices[0].message.content