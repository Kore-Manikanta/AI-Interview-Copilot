def generate_feedback(score):

    if score >= 90:
        return {
            "level": "Excellent",
            "feedback": "Strong understanding of the concept."
        }

    elif score >= 70:
        return {
            "level": "Good",
            "feedback": "Answer is mostly correct but lacks detail."
        }

    elif score >= 50:
        return {
            "level": "Average",
            "feedback": "Basic understanding shown."
        }

    else:
        return {
            "level": "Needs Improvement",
            "feedback": "Review the topic and practice again."
        }