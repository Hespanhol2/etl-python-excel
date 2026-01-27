from pydantic import BaseModel, Field, ValidationError
from typing import Optional
from datetime import date

class MetaAdsReport(BaseModel):
    organizador: int = Field(..., description="Código do organizador")
    ano_mes: str = Field(..., description="Ano e mês de referência")
    dia_da_semana: str = Field(..., description="Dia da semana")
    tipo_dia: str = Field(..., description="Dia útil ou fim de semana")
    objetivo: str = Field(..., description="Objetivo da campanha")
    date: str = Field(..., description="Data do registro")
    adset_name: str = Field(..., description="Nome do conjunto de anúncios")
    amount_spent: float = Field(0.0, ge=0, le= 1200.00, description="Valor gasto")
    link_clicks: Optional[int] = Field(None, description="Cliques no link")
    impressions: Optional[int] = Field(None, description="Impressões")
    conversions: Optional[int] = Field(None, description="Conversões")
    segmentacao: str = Field(..., description="Tipo de segmentação")
    tipo_de_anuncio: str = Field(..., description="Formato do anúncio")
    fase: str = Field(..., description="Fase da campanha")
