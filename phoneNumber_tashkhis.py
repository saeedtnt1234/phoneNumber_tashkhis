import phonenumbers
from phonenumbers import geocoder, carrier

def check_number():
    number = input("شماره تلفن را به صورت بین‌المللی وارد کنید (مثلاً +989123456789): ")

    try:
        phone_number = phonenumbers.parse(number)

        # کشور یا منطقه
        country = geocoder.description_for_number(phone_number, "fa")

        # اپراتور
        operator = carrier.name_for_number(phone_number, "fa")

        print("\nنتیجه بررسی شماره:")
        print(f"شماره تلفن: {number}")
        print(f"کشور / منطقه: {country}")
        print(f"اپراتور: {operator}")

    except phonenumbers.NumberParseException:
        print("شماره وارد شده معتبر نیست!")

check_number()

