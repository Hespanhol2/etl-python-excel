from pydantic import BaseModel, Field, ValidationError, field_validator
from typing import Optional
import math


class MetaAdsReport(BaseModel):

    organizador: int = Field(..., alias="Organizador")
    ano_mes: str = Field(..., alias="Ano_Mes")
    dia_da_semana: str = Field(..., alias="Dia_da_Semana")
    tipo_dia: str = Field(..., alias="Tipo_Dia")
    objetivo: str = Field(..., alias="Objetivo")
    date: str = Field(..., alias="Date")
    adset_name: str = Field(..., alias="AdSet_name")

    amount_spent: float = Field(0.0, ge=0, le=1200.00, alias="Amount_spent")

    link_clicks: Optional[int] = Field(None, alias="Link_clicks")
    impressions: Optional[int] = Field(0, alias="Impressions")

    conversions: Optional[int] = Field(None, alias="Conversions")

    tipo_de_anuncio: str = Field(..., alias="Tipo_de_Anúncio")
    fase: str = Field(..., alias="Fase")

    @field_validator("*", mode="before")
    def tratar_nan_conversions(cls, v):
        if v is None:
            return None
        if isinstance(v, float) and not math.isfinite(v):
            return None
        return v

    model_config = {
        "populate_by_name": True
    }
