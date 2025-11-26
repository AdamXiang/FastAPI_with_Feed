from pydantic import BaseModel
from fastapi_users import schemas
import uuid

# To validate the post creation
class PostCreate(BaseModel):
  title: str
  content: str


# TO validate the creation of post response
class PostResponse(BaseModel):
  title: str
  content: str


class UserRead(schemas.BaseUser[uuid.UUID]):
  pass


class UserCreate(schemas.BaseUserCreate):
  pass


class UserUpdate(schemas.BaseUserUpdate):
  pass