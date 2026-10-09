# schemas.py
from typing import Optional
from pydantic import BaseModel, ConfigDict, Field


#category
class CategoryBase(BaseModel):
    name: str = Field(..., min_length=1)
    description: Optional[str] = None


class CategoryCreate(CategoryBase):
    pass


class CategoryOut(CategoryBase):
    id: int
    model_config = ConfigDict(from_attributes=True)


#cook 
class BookBase(BaseModel):
    title: str = Field(..., min_length=1)
    isbn: str = Field(..., min_length=1)
    publication_year: Optional[int] = None
    stock_quantity: int = Field(default=1, ge=0)
    category_id: int


class BookCreate(BookBase):
    pass


class BookUpdate(BaseModel):
   
    title: Optional[str] = Field(default=None, min_length=1)
    isbn: Optional[str] = Field(default=None, min_length=1)
    publication_year: Optional[int] = None
    stock_quantity: Optional[int] = Field(default=None, ge=0)
    category_id: Optional[int] = None


class BookOut(BookBase):
    id: int
    model_config = ConfigDict(from_attributes=True)
