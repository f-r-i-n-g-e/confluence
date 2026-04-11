"""Hello World Python Project"""

from question import Question, Answer
from animal_tree import animal_classification_tree, mammal_two_legs, insect_movement_question
from confluence_page import ConfluencePage
from confluence_client import ConfluenceClient
from dotenv import load_dotenv
import os


def main():
    """Main entry point"""

    # Create a Confluence page from a sample answer with previous questions
    confluence_page_answer = ConfluencePage(title_prefix="1.1", node=mammal_two_legs, previous_qa_pairs=[])

    confluence_page_question = ConfluencePage(title_prefix="1.1.1", node=insect_movement_question, previous_qa_pairs=[])


    load_dotenv()

    client = ConfluenceClient(
        base_url=os.getenv('CONFLUENCE_URL'),
        username=os.getenv('CONFLUENCE_USERNAME'),
        api_token=os.getenv('CONFLUENCE_API_TOKEN')
    )


    # response = client.upload_page(
    #    page=confluence_page_answer,
    #    space_key="98311",
    #   # parent_page_id=12345  # Optional
    # )
    # print(f"Page created with ID: {response['id']}")

    # question_page_id = client.upload_page(
    #    page=confluence_page_question,
    #    space_key="98311",
    #   # parent_page_id=12345  # Optional
    # )
    # print(f"Page created with ID: {question_page_id}")
    question_page_id =3768349
    answer_page_id = client.upload_page(
       page=confluence_page_answer,
       space_key="98311",
       parent_page_id=question_page_id  # Optional
    )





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
