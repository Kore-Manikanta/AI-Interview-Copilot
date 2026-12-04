from reportlab.pdfgen import canvas


def generate_report(
    role,
    score
):

    file_name = "interview_report.pdf"

    pdf = canvas.Canvas(file_name)

    pdf.setTitle(
        "AI Interview Report"
    )

    pdf.drawString(
        100,
        800,
        "AI Interview Copilot Report"
    )

    pdf.drawString(
        100,
        760,
        f"Role: {role}"
    )

    pdf.drawString(
        100,
        720,
        f"Final Score: {score:.2f}%"
    )

    if score >= 90:
        feedback = "Excellent Performance"

    elif score >= 70:
        feedback = "Good Performance"

    else:
        feedback = "Needs Improvement"

    pdf.drawString(
        100,
        680,
        f"Feedback: {feedback}"
    )

    pdf.save()

    return file_name