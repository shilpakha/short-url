from pydantic import BaseModel, HttpUrl

class URLRequest(BaseModel):
    long_url: HttpUrl

class URLResponse(BaseModel):
    short_url: str

class StatsResponse(BaseModel):
    long_url: str
    clicks: int