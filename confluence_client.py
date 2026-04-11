from confluence_page import ConfluencePage
import requests
from requests.auth import HTTPBasicAuth
import json


class ConfluenceClient:
    """Client for uploading pages to Confluence"""
    
    def __init__(self, base_url: str, username: str, api_token: str):
        """
        Initialize Confluence client
        
        Args:
            base_url: Confluence instance URL (e.g., https://your-domain.atlassian.net)
            username: Confluence username or email
            api_token: Confluence API token
        """
        self.base_url = base_url.rstrip('/')
        self.username = username
        self.api_token = api_token
        self.session = requests.Session()
        self.session.auth = HTTPBasicAuth(username, api_token)
        self.session.headers.update({'Content-Type': 'application/json',
                                     'Accept': 'application/json'})
    
    def search(self):
        """
        Search for pages in Confluence
        
        Returns:
            List of search results
        """
        url = f"{self.base_url}/rest/api/search?limit=1&cql=id%20!=%200%20order%20by%20lastmodified%20desc"
        response = self.session.get(url)
        response.raise_for_status()
        return response.json().get('results', [])


    def upload_page(
        self,
        page: ConfluencePage,
        space_key: str,
        parent_page_id: int | None = None
    ) -> int:
        """
        Upload a Confluence page
        
        Args:
            page: ConfluencePage object to upload
            space_key: Confluence space key where page will be created
            parent_page_id: Optional parent page ID for hierarchy
            
        Returns:
            Created page ID
            
        Raises:
            requests.exceptions.RequestException: If upload fails
        """
        url = f"{self.base_url}/pages"
        
        # Prepare page body content in Confluence storage format
        # body_content = f"<p>{page.body}</p>"
        # if page.image_filename:
        #     body_content += (
        #         f'<p><ac:image><ri:attachment fi:filename="{page.image_filename}" /></ac:image></p>'
        #     )
        body_content= """
        # Hi there
        ## magic
        """


        payload = {
            "spaceId": space_key,
            "status": "current",
            "title": page.title,
            "body": {

                    "value": page.generate_body_as_wiki(),
                    "representation": "wiki"
            }
        }

        if parent_page_id is not None:
            payload["parentId"]=str(parent_page_id)

        print(json.dumps(payload, indent=2))
        
        response = self.session.post(url, json=payload)
        print(response.text)
        response.raise_for_status()

        result = response.json()
        page_id = result.get('id')
        if page_id is None:
            raise ValueError('Confluence page creation response did not include an id')

        try:
            return int(page_id)
        except (TypeError, ValueError):
            raise ValueError(f'Confluence page creation response included a non int page reference {page_id}')
    
    def update_page(
        self,
        page_id: int,
        page: ConfluencePage,
        version: int
    ) -> dict:
        """
        Update an existing Confluence page
        
        Args:
            page_id: ID of the page to update
            page: ConfluencePage object with new content
            version: Current version number of the page
            
        Returns:
            Response dict with updated page details
            
        Raises:
            requests.exceptions.RequestException: If update fails
        """
        url = f"{self.base_url}/rest/api/content/{page_id}"
        
        body_content = f"<p>{page.body}</p>"
        if page.image_filename:
            body_content += (
                f'<p><ac:image><ri:attachment fi:filename="{page.image_filename}" /></ac:image></p>'
            )
        
        payload = {
            "version": {"number": version + 1},
            "title": page.title,
            "body": {
                "storage": {
                    "value": body_content,
                    "representation": "storage"
                }
            }
        }
        
        response = self.session.put(url, json=payload)
        response.raise_for_status()
        
        return response.json()
    
    def get_page(self, page_id: int) -> dict:
        """
        Retrieve page details from Confluence
        
        Args:
            page_id: ID of the page to retrieve
            
        Returns:
            Page details dict
            
        Raises:
            requests.exceptions.RequestException: If retrieval fails
        """
        url = f"{self.base_url}/rest/api/content/{page_id}"
        response = self.session.get(url)
        response.raise_for_status()
        
        return response.json()
