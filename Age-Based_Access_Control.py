def get_access_message(age):
    if age < 0 or age > 120:
        return None  # Invalid age
    elif age < 12:
        return "You are a child. Entry not allowed without adult."
    elif age < 18:
        return "Teenager. Restricted content may apply."
    elif age < 60:
        return "Access granted. Welcome!"
    else:
        return "Senior citizen access. Discounts may apply!"

# --- Main Execution ---
try:
    total_people = int(input("How many people do you want to check? "))

    for i in range(1, total_people + 1):
        print("\nPerson #{}".format(i))
        age_input = int(input("Enter age: "))
        access_msg = get_access_message(age_input)

        if access_msg is None:
            print("Invalid age entered.")
        else:
            print(access_msg)

except ValueError:
    print("Please enter a numeric value for age.")
