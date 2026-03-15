def detect_phishing(subject):

    phishing_keywords = [
        "password",
        "bank",
        "verify",
        "urgent",
        "account suspended",
        "click link"
    ]

    subject = subject.lower()

    for word in phishing_keywords:
        if word in subject:
            return "Phishing"

    return "Safe"