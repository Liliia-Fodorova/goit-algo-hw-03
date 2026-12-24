import re


def normalize_phone(phone_number):
    cleaned_phone = re.sub(r"[^0-9+]", "", phone_number)

    if cleaned_phone.startswith("+"):
        return "+" + cleaned_phone[1:].replace("+", "")
    
    elif cleaned_phone.startswith("380"):
        return "+" + cleaned_phone.replace("+", "")
    
    else:
        return "+38" + cleaned_phone.replace("+", "")
    

print(normalize_phone("/076-1707839"))    

print(normalize_phone("067\t123 4567"))
print(normalize_phone("(095) 234-5678\n"))
print(normalize_phone("+380 44 123 4567"))
print(normalize_phone("380501234567"))
print(normalize_phone("    +38(050)123-32-34"))
print(normalize_phone("     0503451234"))
print(normalize_phone("(050)8889900"))
print(normalize_phone("38050-111-22-22"))
print(normalize_phone("38050 111 22 11   "))


print(normalize_phone("+380+501234567"))
print(normalize_phone("050+1234567"))
print(normalize_phone("38050+1234567"))
print(normalize_phone("++380501234567"))
print(normalize_phone("+31612345678"))