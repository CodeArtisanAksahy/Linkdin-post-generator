import json
from llm_helper import llm
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.exceptions import OutputParserException


def process_posts(raw_file_path, processed_file_path):
    if not processed_file_path:
        raise ValueError("processed_file_path must be provided")

    with open(raw_file_path, encoding="utf-8") as file:
        posts = json.load(file)

    enriched_posts = []

    for post in posts:
        metadata = extract_metadata(post["text"])
        post_with_metadata = post | metadata
        enriched_posts.append(post_with_metadata)

    unified_tags = get_unified_tags(enriched_posts)

    for post in enriched_posts:
        post["tags"] = list({unified_tags.get(tag, tag) for tag in post["tags"]})

    with open(processed_file_path, "w", encoding="utf-8") as outfile:
        json.dump(enriched_posts, outfile, indent=4, ensure_ascii=False)

    print("✅ Posts processed successfully")


def extract_metadata(post: str):
    template = """
You are given a LinkedIn post. Extract metadata.

Rules:
1. Return ONLY valid JSON (no explanation).
2. JSON must have exactly these keys:
   - line_count (number)
   - language (English or Hinglish)
   - tags (array, max 2 items)

Post:
{post}
"""

    prompt = PromptTemplate.from_template(template)
    parser = JsonOutputParser()

    chain = prompt | llm | parser

    try:
        return chain.invoke({"post": post})
    except OutputParserException:
        return {
            "line_count": post.count("\n") + 1,
            "language": "Unknown",
            "tags": []
        }


def get_unified_tags(posts_with_metadata):
    unique_tags = set()
    for post in posts_with_metadata:
        unique_tags.update(post["tags"])

    if not unique_tags:
        return {}

    template = """
You are given a list of tags.

Unify them following rules:
1. Merge similar tags.
2. Use Title Case.
3. Return ONLY valid JSON.
4. JSON must map original tag → unified tag.

Tags:
{tags}
"""

    prompt = PromptTemplate.from_template(template)
    parser = JsonOutputParser()

    chain = prompt | llm | parser

    try:
        return chain.invoke({"tags": ", ".join(unique_tags)})
    except OutputParserException:
        return {tag: tag for tag in unique_tags}


if __name__ == "__main__":
    process_posts("data/raw_posts.json", "data/processed_posts.json")
