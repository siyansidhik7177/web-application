def get_response(message):

    message = message.lower()


    if "resume" in message:

        return (
            "Improve your resume by adding "
            "projects, skills and measurable achievements."
        )


    elif "interview" in message:

        return (
            "Prepare interview answers based on "
            "your projects and technical skills."
        )


    elif "skills" in message:

        return (
            "For data analyst roles learn "
            "Python, SQL, Excel, Statistics and ML."
        )


    else:

        return (
            "I am your AI Career Assistant. "
            "Ask me about resume, skills or interviews."
        )