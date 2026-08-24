from typing import Literal
from pydantic import BaseModel, Field

Category = Literal["coding_preferences", "response_style", "language_preferences", "learning_preferences"]

class PreferenceCreate(BaseModel):
    category: Category
    key: str = Field(min_length=1, max_length=100)
    value: str = Field(min_length=1, max_length=1000)
    enabled: bool = True

class PreferenceUpdate(BaseModel):
    category: Category | None = None
    key: str | None = Field(default=None, min_length=1, max_length=100)
    value: str | None = Field(default=None, min_length=1, max_length=1000)
    enabled: bool | None = None

class PreferenceView(PreferenceCreate):
    id: str
    source: str
    created_at: str | None = None
    updated_at: str | None = None
