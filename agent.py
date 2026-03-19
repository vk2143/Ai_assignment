import openai

def generate_test_cases(feature):
    prompt = f"""
    Generate QA test cases for: {feature}
    Include:
    - Test Case ID
    - Steps
    - Expected Result
    """

    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}]
    )

    return response['choices'][0]['message']['content']


def generate_selenium_script(feature):
    prompt = f"""
    Generate Selenium Java code for: {feature}
    Use TestNG framework.
    """

    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}]
    )

    return response['choices'][0]['message']['content']


if __name__ == "__main__":
    feature = input("Enter feature: ")

    print("\n--- Test Cases ---")
    print(generate_test_cases(feature))

    print("\n--- Selenium Code ---")
    print(generate_selenium_script(feature))