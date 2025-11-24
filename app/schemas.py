from pydantic import BaseModel

# To validate the post creation
class PostCreate(BaseModel):
  title: str
  content: str


# TO validate the creation of post response
class PostResponse(BaseModel):
  title: str
  content: str