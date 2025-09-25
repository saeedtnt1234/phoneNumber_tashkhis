import phonenumbers
from phonenumbers import geocoder, carrier

def check_number():
    number = input("Enter the phone number in international format (e.g., +989123456789): ")

    try:
        phone_number = phonenumbers.parse(number)

        # Country or region
        country = geocoder.description_for_number(phone_number, "en")

        # Carrier / operator
        operator = carrier.name_for_number(phone_number, "en")

        print("\nPhone number details:")
        print(f"Phone Number: {number}")
        print(f"Country / Region: {country}")
        print(f"Carrier / Operator: {operator}")

    except phonenumbers.NumberParseException:
        print("The entered phone number is not valid!")

# Run the program
while True:
  check_number()
