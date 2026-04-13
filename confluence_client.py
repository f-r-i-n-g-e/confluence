from confluence_page import ConfluencePage
import requests
from requests.auth import HTTPBasicAuth
import json


class ConfluenceClient:
    """Client for uploading pages to Confluence"""
    
    def __init__(self, base_url: str, username: str, api_token: str, space_key: str, space_id: str):
        """
        Initialize Confluence client
        
        Args:
            base_url: Confluence instance URL (e.g., https://your-domain.atlassian.net)
            username: Confluence username or email
            api_token: Confluence API token
        """
        self.base_url = f"{base_url}/wiki/api/v2"
        self.username = username
        self.api_token = api_token
        self.space_key = space_key
        self.space_id = space_id
        self.session = requests.Session()
        self.session.auth = HTTPBasicAuth(username, api_token)
        self.session.headers.update({'Content-Type': 'application/json',
                                     'Accept': 'application/json'})
        self.link_base_url = f"{base_url}/wiki/spaces/{self.space_key}/pages"
    


    def create_placeholder_page(
        self,
        page_title: str,
        parent_page_id: int | None = None,

    ) -> int:
        """
        Upload a Confluence page
        
        Args:
            page: ConfluencePage object to upload
            parent_page_id: Optional parent page ID for hierarchy
            body_value: Optional explicit body text to use instead of the page object
            
        Returns:
            Created page ID
            
        Raises:
            requests.exceptions.RequestException: If upload fails
        """
        url = f"{self.base_url}/pages"
    
        payload = {
            "spaceId": self.space_id,
            "status": "current",
            "title": page_title,
            "body": {
                "value": "Page content will be updated after the tree has been created.",
                "representation": "wiki"
            }
        }

        if parent_page_id is not None:
            payload["parentId"] = str(parent_page_id)

        response = self.session.post(url, json=payload)
        if not response.ok:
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
        title: str,
        body_value: str,
        representation: str = "wiki"
    ) -> dict:
        """
        Update an existing Confluence page
        
        Args:
            page_id: ID of the page to update
            title: Title for the updated page
            body_value: Updated body content
            representation: Body representation format for Confluence (default: wiki)
            
        Returns:
            Response dict with updated page details
            
        Raises:
            requests.exceptions.RequestException: If update fails
        """
        url = f"{self.base_url}/pages/{page_id}"
        current_version = 1
        try:
            page_details = self.get_page(page_id)
            current_version = page_details.get('version', {}).get('number', 1)
        except Exception:
            current_version = 1

        payload = {
            "id": str(page_id),
            "status": "current",
            "title": title,
            "body": {
                "value": body_value,
                "representation": representation
            },
            "version": {
                "number": current_version + 1,
                "message": "Update contents with links"
            }
        }

        response = self.session.put(url, json=payload)
        if not response.ok:
            print(response.text)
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
        url = f"{self.base_url}/pages/{page_id}"
        response = self.session.get(url)
        response.raise_for_status()
        
        return response.json()
