from pydantic import BaseModel, Field

class LoteNuevo(BaseModel):
    nombre_cultivo: str = Field( min_length = 1, max_length = 80)
    area: str = Field( min_length = 1, max_length = 80)
    descripcion_lote: str = Field( min_length = 1, max_length = 100)
    cantidad_semilla: int = Field( ge = 1 )
        
class Lote(LoteNuevo):
        id: int