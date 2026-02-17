from pydantic import BaseModel, Field
from typing import List, Optional

class Article(BaseModel):
    """
        Using PyDantic to create the Article class allows us to easily validate the data we receive from the API.
    """
    article_id: str
    title: str
    description: str
    link: str
    media_url: str
    published_date: str
    source: str
    category: str
    topics: List[str] = Field(default_factory=list)
    people: Optional[List[str]] = Field(default_factory=list)
    author: List[str] = Field(default_factory=list)
    # summary/content is not in the API, so we give it a default
    content: str = ""
    summary: List[str] = []