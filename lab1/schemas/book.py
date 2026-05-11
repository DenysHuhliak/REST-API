from pydantic import BaseModel, Field, ConfigDict
from enum import Enum
from uuid import UUID

class BookStatus(str, Enum):
    AVAILABLE = "available"
    ISSUED = "issued"

class BookBase(BaseModel):
    title: str = Field(..., description="Назва книги", min_length=1)
    author: str = Field(..., description="Автор книги", min_length=1)
    description: str = Field(..., description="Опис книги")
    status: BookStatus = Field(default=BookStatus.AVAILABLE, description="Статус: available або issued")
    year: int = Field(..., description="Рік випуску", gt=0)

class BookCreate(BookBase):
    pass

class BookResponse(BookBase):
    id: UUID
    
    model_config = ConfigDict(from_attributes=True)