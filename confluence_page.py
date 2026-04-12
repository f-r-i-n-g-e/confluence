"""Confluence page generation from Answer objects"""

from question import Answer, Question


class ConfluencePage:
    """Represents a Confluence page that can be uploaded"""

    def __init__(self, title_prefix: str, node: Question | Answer, previous_qa_pairs: list[tuple[str, str]] | None = None):
        self.title = f"{title_prefix} {node.title}"
        self.node = node
        self.previous_qa_pairs = previous_qa_pairs

    def generate_body_as_wiki(
        self,
        child_links: dict[str, int] | None = None,
        link_base_url: str | None = None,
    ) -> str:
        """Generate the body content in Confluence wiki markup format"""
        
        if isinstance(self.node, Answer):
            return self._generate_answer_page_wiki()
        elif isinstance(self.node, Question):
            return self._generate_question_page_wiki(child_links, link_base_url)


    def _generate_previous_answers(self) -> list[str]:
        """Generate a list of previous questions and answers in wiki markup format"""

        wiki_lines = []
        if self.previous_qa_pairs:
            wiki_lines.append("h2. Previous Questions")
            for idx, (question_text, answer_text) in enumerate(self.previous_qa_pairs, 1):
                wiki_lines.append(f"* {idx}. {question_text}: {answer_text}")
        return wiki_lines

    def _generate_question_page_wiki(
        self,
        child_links: dict[str, int] | None = None,
        link_base_url: str | None = None
    ) -> str:
        """
        Generate a question page in Confluence wiki markup format
        
        Args:
            title: Page title
            current_question: The current Question object with options
            previous_qa_pairs: List of tuples (question_text, answer_text) for previous questions (optional)
            
        Returns:
            Wiki markup string for the question page
        """
        wiki_lines = []
        
        # Add title
        wiki_lines.append(f"h1. {self.node.title}")
        wiki_lines.append("")
        
        wiki_lines.extend(self._generate_previous_answers())
        if self.previous_qa_pairs:
            wiki_lines.append("")
        
        # Add current question
        wiki_lines.append("h2. Current Question")
        wiki_lines.append(f"*{self.node.question_text}*")
        wiki_lines.append("")
        
        # Add answer options
        wiki_lines.append("h3. Options")
        for option_name in self.node.answers.keys():
            if child_links and option_name in child_links and link_base_url:
                page_id = child_links[option_name]
                page_url = f"{link_base_url}/{page_id}"
                wiki_lines.append(f"* [{option_name}|{page_url}]")
            else:
                raise ValueError(f"Missing link for option '{option_name}' in question '{self.node.title}'")
        
        return "\n".join(wiki_lines)


    def _generate_answer_page_wiki(self) -> str:
        """
        Generate an answer page in Confluence wiki markup format
        
        Args:
            title: Page title
            current_answer: The current Answer object
            previous_qa_pairs: List of tuples (question_text, answer_text) for previous questions (optional)
            
        Returns:
            Wiki markup string for the answer page
        """
        wiki_lines = []
        
        # Add title
        wiki_lines.append(f"h1. {self.node.title}")
        wiki_lines.append("")

        wiki_lines.extend(self._generate_previous_answers())
        if self.previous_qa_pairs:
            wiki_lines.append("")
            
        # Add current answer
        wiki_lines.append("h2. Rule")
        wiki_lines.append(f"*{self.node.body_text}*")
        wiki_lines.append("")
        wiki_lines.append(self.node.filename)

        return "\n".join(wiki_lines)
