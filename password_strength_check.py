import string

def password_strength_check(password):
    """
    Checks password strength based on length, character variety, and presence of digits/special chars.
    Returns a string indicating strength level.
    """
    if not password:
        return "Password cannot be empty"
    
    score = 0
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = any(c in string.punctuation for c in password)  # Use string.punctuation for specials
    
    if has_upper: score += 1
    if has_lower: score += 1
    if has_digit: score += 1
    if has_special: score += 2
    if len(password) >= 8: score += 2
    if len(password) >= 12: score += 1
    
    if score >= 7:
        return "Strong"
    elif score >= 4:
        return "Medium"
    else:
        return "Weak"

password = input("Please enter your password: ")
print(password_strength_check(password))







#if you don`t understand the code, here is a simpler version of it:`




# # This script checks the strength of a password based on several criteria:
# - Presence of uppercase letters (+1 point)
# - Presence of lowercase letters (+1 point)
# - Presence of digits (+1 point)
# - Presence of special characters (+2 points)
# - Length of 8 or more characters (+2 points)
# - Length of 12 or more characters (+1 point)
# Scores are categorized as: Weak (<4), Medium (4-6), Strong (7+)
# If you don't understand the code, this explanation helps clarify how it works.

password=input("please enter your password: ")
# string_int="0123456789"
# special_char="$@£>.;:*^!|%"
# def password_strength_check(password):
#     strength_score = 0
#     for char in password:
#         if char in special_char:
#             strength_score += 2
#         if char.isupper():
#             strength_score += 1
#     for char in password:
#         if char in string_int:
#             strength_score += 1
#             break
#     if len(password) >= 8:
#         strength_score += 3
#     if strength_score >8:
#         return "the password is strong"
#     elif strength_score >5:
#         return "the password is medium"
#     else:
#         return "the password is weak"
# print(password_strength_check(password))
