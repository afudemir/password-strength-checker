import re

def check_password_strength(password):
    score = 0

    if len(password) >= 8:
        score += 1

    if re.search(r"[A-Z]", password):
        score += 1

    if re.search(r"[a-z]", password):
        score += 1

    if re.search(r"[0-9]", password):
        score += 1

    if re.search(r"[!@#$%^&*()_+\-=\[\]{};':\"\\|,.<>\/?]", password):
        score += 1

    if score <= 2:
        return "Zayıf"
    elif score == 3 or score == 4:
        return "Orta"
    else:
        return "Güçlü"

if __name__ == "__main__":
    pwd = input("Şifrenizi girin: ")
    result = check_password_strength(pwd)
    print("Şifre Güçlülüğü:", result)
