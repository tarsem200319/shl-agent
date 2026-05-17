def generate_reply(messages):

    last_msg = messages[-1].content.lower()

    # 1. Vague query → ask clarification
    if "java" in last_msg or "developer" in last_msg:
        if "mid" not in last_msg and "senior" not in last_msg:
            return {
                "reply": "Sure 👍 What is the seniority level?",
                "recommendations": [],
                "end_of_conversation": False
            }

    # 2. After enough info → recommend
    if "mid" in last_msg or "senior" in last_msg:

        return {
            "reply": "Got it 👍 Here are suitable SHL assessments:",
            "recommendations": [
                {
                    "name": "OPQ32r",
                    "url": "https://www.shl.com/",
                    "test_type": "P"
                },
                {
                    "name": "Java 8 (New)",
                    "url": "https://www.shl.com/",
                    "test_type": "K"
                }
            ],
            "end_of_conversation": False
        }

    # 3. Default fallback
    return {
        "reply": "Can you please share more details about the role?",
        "recommendations": [],
        "end_of_conversation": False
    }