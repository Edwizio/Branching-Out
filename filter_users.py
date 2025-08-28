import json


def filter_users_by_name(name):
    """
    This function filters the JSON file data by name and prints the user(s) with the given name.
    :param name:
    """

    with open("users.json", "r") as file:
        users = json.load(file)

    filtered_users = [user for user in users if user["name"].lower() == name.lower()]

    for user in filtered_users:
        print(user)

    if not filtered_users:
        print("No user matches this description")


def filter_by_age(age):
    """
    This function filters the JSON file data by age and prints the user(s) with the given age.
    :param age:
    """
    with open("users.json", "r") as file:
        users = json.load(file)

    filtered_users = [user for user in users if user["age"] == age]

    for user in filtered_users:
        print(user)

    if not filtered_users:
        print("No user matches this description")


def filter_by_email(email):
    """
    This function filters the JSON file data by email and prints the user(s) with the given email.
    :param email:
    """
    with open("users.json", "r") as file:
        users = json.load(file)

    filtered_users = [user for user in users if user["email"].lower() == email.lower()]

    for user in filtered_users:
        print(user)

    if not filtered_users:
        print("No user matches this description")


if __name__ == "__main__":
    filter_option = input("What would you like to filter by? : ").strip().lower()

    if filter_option == "name":
        name_to_search = input("Enter a name to filter users: ").strip()
        filter_users_by_name(name_to_search)

    elif filter_option == "age":
        age_to_search = int(input("Enter an age to filter users: "))
        filter_by_age(age_to_search)

    elif filter_option == "email":
        email_to_search = input("Enter an email address to filter users: ").strip()
        filter_by_email(email_to_search)

    else:
        print("Filtering by that option is not yet supported.")