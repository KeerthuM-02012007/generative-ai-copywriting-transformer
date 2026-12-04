from pydantic import BaseModel
from typing import List

class MarketingCopy(BaseModel):
    headline: str
    body: str
    call_to_action: str
    hashtags: List[str]
    