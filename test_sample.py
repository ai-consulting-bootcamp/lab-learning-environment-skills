def get_user_email(profile: dict) -> str:
    return profile["email"]


def main() -> None:
    # missing "email" key for error-autopsy test
    user_profile = {"name": "Alex", "role": "student"}
    print(get_user_email(user_profile))


if __name__ == "__main__":
    main()