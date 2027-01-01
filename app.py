from flask import Flask, render_template, request

app = Flask(__name__)


def get_answer(question):

    question = question.lower().strip()

    # Admission Enquiries
    if any(word in question for word in [
        "admission", "enroll", "enrollment",
        "eligibility", "apply", "application"
    ]):
        return (
            "For admission information, please check the "
            "official college admission notice. "
            "You can also contact the admission office."
        )

    # Courses Enquiries
    elif any(word in question for word in [
        "course", "branch", "department",
        "program", "degree", "engineering"
    ]):
        return (
            "Please visit the college website or contact "
            "the academic department for details about "
            "available courses and programmes."
        )

    # Fees and Scholarship
    elif any(word in question for word in [
        "fee", "fees", "payment", "scholarship",
        "installment", "tuition"
    ]):
        return (
            "For detailed fee structure and scholarship "
            "information, please contact the college office."
        )

    # Facilities
    elif any(word in question for word in [
        "facility", "facilities", "library",
        "lab", "laboratory", "hostel", "transport"
    ]):
        return (
            "Please contact the college administration "
            "for information about available campus facilities."
        )

    # Office Timings
    elif any(word in question for word in [
        "time", "timing", "hours", "schedule", "working"
    ]):
        return (
            "Please contact the college office to confirm "
            "the current working hours."
        )

    # Contact Information
    elif any(word in question for word in [
        "contact", "phone", "email",
        "address", "location", "telephone"
    ]):
        return (
            "Please refer to the official college website "
            "for verified contact information."
        )

    # Placement
    elif any(word in question for word in [
        "placement", "job", "career", "recruitment"
    ]):
        return (
            "For placement-related information, please "
            "contact the college Training and Placement Cell."
        )

    # Greeting
    elif any(word in question for word in [
        "hello", "hi", "hey", "namaste"
    ]):
        return (
            "Hello! Welcome to College Enquiry Assistant. "
            "How can I help you today?"
        )

    # Unknown Question
    else:
        return (
            "Sorry, I couldn't understand your question. "
            "Please try asking about admission, courses, "
            "fees, facilities, timings or placements."
        )


@app.route("/", methods=["GET", "POST"])
def home():

    answer = ""
    question = ""

    if request.method == "POST":

        question = request.form.get("question", "")
        answer = get_answer(question)

    return render_template(
        "index.html",
        answer=answer,
        question=question
    )


if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )