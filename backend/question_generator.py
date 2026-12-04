from backend.skill_questions import skill_questions


def generate_questions(skills):

    questions = []

    for skill in skills:

        if skill in skill_questions:

            questions.extend(
                skill_questions[skill]
            )

    return questions
