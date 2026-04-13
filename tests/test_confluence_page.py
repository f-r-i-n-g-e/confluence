import unittest

from confluence_page import ConfluencePage
from question import Question, Answer


class ConfluencePageTests(unittest.TestCase):
    def test_generate_question_page_wiki(self):
        question = Question(
            title="Leg Count",
            question_text="How many legs?",
            answers={
                "Two legs": Answer(title="Human", body_text="Bipedal mammal.", filename="images/human.jpg"),
                "Four legs": Answer(title="Lion", body_text="Large carnivorous mammal.", filename="images/lion.jpg")
            }
        )

        page = ConfluencePage(
            title_prefix="1",
            node=question,
            previous_qa_pairs=[("Animal Classification", "Mammal", 10)]
        )

        wiki = page.generate_body_as_wiki(
            child_links={"Two legs": 11, "Four legs": 12},
            link_base_url="https://example.atlassian.net/wiki/spaces/TEST/pages"
        )

        self.assertIn("h2. How many legs?", wiki)
        self.assertIn("[Two legs|https://example.atlassian.net/wiki/spaces/TEST/pages/11]", wiki)
        self.assertIn("[Four legs|https://example.atlassian.net/wiki/spaces/TEST/pages/12]", wiki)
        self.assertIn("h2. Previous Answers", wiki)
        self.assertIn("[Animal Classification|https://example.atlassian.net/wiki/spaces/TEST/pages/10] Mammal", wiki)

    def test_generate_answer_page_wiki(self):
        answer = Answer(
            title="Rabbit",
            body_text="Small furry mammal known for hopping.",
            filename="images/rabbit.jpg"
        )

        page = ConfluencePage(
            title_prefix="1.2",
            node=answer,
            previous_qa_pairs=[("Leg Count", "Four legs", 5)]
        )

        wiki = page.generate_body_as_wiki(
            link_base_url="https://example.atlassian.net/wiki/spaces/TEST/pages"
        )

        self.assertIn("h2. Rabbit", wiki)
        self.assertIn("*Small furry mammal known for hopping.*", wiki)
        self.assertIn("images/rabbit.jpg", wiki)
        self.assertIn("h2. Previous Answers", wiki)
