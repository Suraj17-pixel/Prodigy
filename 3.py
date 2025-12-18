import re

def assess_password_strength(password):
    feedback = []
    strength_score = 0

    # Check length
    if len(password) >= 12:
        strength_score += 2
    elif len(password) >= 8:
        strength_score += 1
    else:
        feedback.append("Password is too short. Use at least 8 characters.")

    # Check for uppercase letters
    if re.search(r'[A-Z]', password):
        strength_score += 1
    else:
        feedback.append("Add at least one uppercase letter.")

    # Check for lowercase letters
    if re.search(r'[a-z]', password):
        strength_score += 1
    else:
        feedback.append("Add at least one lowercase letter.")

    # Check for numbers
    if re.search(r'[0-9]', password):
        strength_score += 1
    else:
        feedback.append("Add at least one number.")

    # Check for special characters
    if re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        strength_score += 1
    else:
        feedback.append("Add at least one special character (!@#$%^&* etc.).")

    # Determine strength level
    if strength_score >= 6:
        strength_level = "Very Strong"
    elif strength_score >= 4:
        strength_level = "Strong"
    elif strength_score >= 2:
        strength_level = "Moderate"
    else:
        strength_level = "Weak"

    return {
        "strength_level": strength_level,
        "feedback": feedback
    }


# Example usage
password = input("Enter your password: ")
result = assess_password_strength(password)

print(f"Password Strength: {result['strength_level']}")
if result['feedback']:
    print("Suggestions to improve:")
    for tip in result['feedback']:
        print("-", tip)
