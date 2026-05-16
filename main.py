
from dataclasses import dataclass, field
from question import Question, Answer
from animal_tree import animal_classification_tree,four_leg_question
from confluence_page import ConfluencePage
from confluence_client import ConfluenceClient
from dotenv import load_dotenv
import os


def require_env(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise EnvironmentError(f"Missing required environment variable: {name}")
    return value


@dataclass
class PageSpec:
    node: Question | Answer
    title_prefix: str
    option_label: str | None = None
    page_id: int | None = None
    children: list['PageSpec'] = field(default_factory=list)

    def title(self) -> str:
        return ConfluencePage.generate_title(self.title_prefix, self.node.title)


def build_page_tree(node: Question | Answer, title_prefix: str = "1", option_label: str | None = None) -> PageSpec:
    spec = PageSpec(node=node, title_prefix=title_prefix, option_label=option_label)
    if node.filename:
        if not os.path.isfile(f"images/{node.filename}"):
            raise FileNotFoundError(f"Image file not found for node '{node.title}': images/{node.filename}")

    if hasattr(node, 'answers'):
        for idx, (label, child) in enumerate(node.answers.items(), start=1):
            child_prefix = f"{title_prefix}.{idx}"
            spec.children.append(build_page_tree(child, title_prefix=child_prefix, option_label=label))

    return spec


def create_page_placeholders(
    client: ConfluenceClient,
    spec: PageSpec,
    parent_page_id: int | None = None
) -> None:
    spec_title = spec.title()
    spec.page_id = client.create_placeholder_page(spec_title, parent_page_id)
    print(f"Created placeholder page '{spec_title}' with ID: {spec.page_id} parent: {parent_page_id}")

    for child_spec in spec.children:
        create_page_placeholders(
            client=client,
            spec=child_spec,
            parent_page_id=spec.page_id
        )


def update_page_contents(
    client: ConfluenceClient,
    spec: PageSpec,
    previous_qa_pairs: list[tuple[str, str, int]]
) -> None:
    child_links: dict[str, int] = {}

    for child_spec in spec.children:
        if child_spec.page_id is None:
            raise ValueError(f"Missing page ID for child node '{child_spec.title_prefix}'")
        child_links[child_spec.option_label] = child_spec.page_id  # type: ignore[arg-type]

    page = ConfluencePage(
        title_prefix=spec.title_prefix,
        node=spec.node,
        previous_qa_pairs=previous_qa_pairs
    )
  
    body_value = page.generate_body_as_wiki(child_links=child_links, link_base_url=client.link_base_url)

    if spec.page_id is None:
        raise ValueError(f"Missing page ID for node '{spec.title_prefix}'")

    if spec.node.filename:
        image_path=f"images/{spec.node.filename}" 
        if not os.path.isfile(image_path):
            raise FileNotFoundError(f"Image file not found: {image_path}")
        client.upload_image_attachment(spec.page_id, image_path)

    client.update_page(
        page_id=spec.page_id,
        title=page.title,
        body_value=body_value,
        representation="wiki"
    )
    print(f"Updated page '{page.title}' with body content.")

    for child_spec in spec.children:
        update_page_contents(
            client=client,
            spec=child_spec,
            previous_qa_pairs=previous_qa_pairs + [(spec.node.question_text, child_spec.option_label, spec.page_id)]
        )


def main():
    """Main entry point"""

    load_dotenv()

    client = ConfluenceClient(
        base_url=require_env('CONFLUENCE_URL'),
        username=require_env('CONFLUENCE_USERNAME'),
        api_token=require_env('CONFLUENCE_API_TOKEN'),
        space_key=require_env('CONFLUENCE_SPACE_KEY'),
        space_id=require_env('CONFLUENCE_SPACE_ID'),
        link_base_url=require_env('CONFLUENCE_LINK_BASE_URL')
    )



    root_spec = build_page_tree(animal_classification_tree)
    #root_spec = build_page_tree(four_leg_question)
    
    create_page_placeholders(
        client=client,
        spec=root_spec
    )

    update_page_contents(
        client=client,
        spec=root_spec,
        previous_qa_pairs=[])

    print(f"Root tree page created and linked with root ID: {root_spec.page_id}")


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
