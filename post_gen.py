from llm_helper import llm
from few_shot import FewShotPosts


few_shot = FewShotPosts()


def get_length_str(length):
    if length == "Short":
        return "1 to 5 lines"
    if length == "Medium":
        return "6 to 10 lines"
    if length == "Long":
        return "11 to 15 lines"


def get_prompt(length, language, tag):
    length_str = get_length_str(length)

    prompt = f"""
Generate a LinkedIn post using the below information. No preamble.

1) Topic: {tag}
2) Length: {length_str}
3) Language: {language}
If Language is Hinglish then it means it is a mix of Hindi and English.
The script must always be in English letters.
"""

    examples = few_shot.get_filtered_posts(length, language, tag)

    if len(examples) > 0:
        prompt += "\nUse the writing style of the examples below.\n"

    for i, post in enumerate(examples):
        prompt += f"\nExample {i+1}:\n{post['text']}\n"
        if i == 1:
            break

    return prompt


def generate_post(length, language, tag):
    prompt = get_prompt(length, language, tag)
    response = llm.invoke(prompt)
    return response.content
