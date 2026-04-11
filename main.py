"""Hello World Python Project"""

from question import Question, Answer
from animal_tree import animal_classification_tree
from confluence_page import ConfluencePage
from confluence_client import ConfluenceClient
from dotenv import load_dotenv
import os


def upload_page_tree(
    client: ConfluenceClient,
    node: Question | Answer,
    space_key: str,
    title_prefix: str = "1",
    parent_page_id: int | None = None,
    previous_qa_pairs: list[tuple[str, str]] | None = None
) -> int:
    """Recursively upload a Confluence page tree."""
    page = ConfluencePage(
        title_prefix=title_prefix,
        node=node,
        previous_qa_pairs=previous_qa_pairs or []
    )
    page_id = client.upload_page(
        page=page,
        space_key=space_key,
        parent_page_id=parent_page_id
    )
    print(f"Created page '{page.title}' with ID: {page_id} parent: {parent_page_id}")

    if isinstance(node, Question):
        for idx, (option_label, child) in enumerate(node.answers.items(), start=1):
            child_prefix = f"{title_prefix}.{idx}"
            upload_page_tree(
                client=client,
                node=child,
                space_key=space_key,
                title_prefix=child_prefix,
                parent_page_id=page_id,
                previous_qa_pairs=(previous_qa_pairs or []) + [(node.question_text, option_label)]
            )

    return page_id


def main():
    """Main entry point"""

    load_dotenv()

    client = ConfluenceClient(
        base_url=os.getenv('CONFLUENCE_URL'),
        username=os.getenv('CONFLUENCE_USERNAME'),
        api_token=os.getenv('CONFLUENCE_API_TOKEN')
    )

    root_page_id = upload_page_tree(
        client=client,
        node=animal_classification_tree,
        space_key="98311"
    )

    print(f"Root tree page created with ID: {root_page_id}")



# 3. Update an existing page:
#    response = client.update_page(
#        page_id=12345,
#        page=confluence_page,
#        version=1  # Current version number
#    )

# 4. Retrieve page details:
#    page_details = client.get_page(page_id=12345)
#     """)


if __name__ == "__main__":
    main()
