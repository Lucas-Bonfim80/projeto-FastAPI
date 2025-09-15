from pydantic import BaseModel as SCBaseModel
from typing import Optional

class CursoSchema(SCBaseModel):
    id: Optional[int] = None
    titulo: str
    aulas: int
    horas: int
    
    model_config = {
        "from_attributes": True  # substitui 'orm_mode=True' do v1
    }
