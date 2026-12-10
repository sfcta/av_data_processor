import numpy as np
from math import nan, isnan
from typing import Any, Annotated, Optional, TypeVar
from datetime import datetime
from data_models.SF311.fields import *
from pydantic import BaseModel, HttpUrl, Field, computed_field
from pydantic.functional_validators import AfterValidator, BeforeValidator
from utils.helpers import primary_type_or_na_or_redacted, primary_type_or_redacted, coerce_nan_to_none, compare_if_numeric, coerce_nan_to, coerce_str_to_number, numeric_str_to_float
from utils.regex import numeric_re, redacted_re, na_re, missing_field_re, not_provided_re


def coerce_nan_to_none(x: Any) -> Any:
    if isinstance(x, float) and np.isnan(x):
        return None
    return x

T = TypeVar('T')

NoneOrNan = Annotated[Optional[T], BeforeValidator(coerce_nan_to_none)]

class Cases(BaseModel):
    case_id: int = Field(alias='CaseID') # str = Field(alias='CaseID', pattern='\d+')
    opened: NoneOrNan[datetime] = Field(alias='Opened')
    closed: NoneOrNan[datetime] = Field(alias='Closed')
    updated: NoneOrNan[datetime] = Field(alias='Updated')
    status: str = Field(alias='Status')
    status_note: str | NoneOrNan = Field(alias='Status Notes')
    responsible_agency: str = Field(alias='Responsible Agency')
    category: str = Field(alias='Category')
    request_type: str = Field(alias='Request Type')
    request_details: str | NoneOrNan = Field(alias='Request Details')
    address: str | NoneOrNan = Field(alias='Address')
    street: str | NoneOrNan = Field(alias='Street')
    supervisor_district: float | NoneOrNan = Field(alias='Supervisor District')
    neighborhood: str | NoneOrNan = Field(alias='Neighborhood')
    analysis_neighborhood: str | NoneOrNan = Field(alias='Analysis Neighborhood')
    police_district: str | NoneOrNan = Field(alias='Police District')
    latitude: float | NoneOrNan = Field(alias='Latitude')
    longitude: float | NoneOrNan = Field(alias='Longitude')
    point_geom: str | NoneOrNan = Field(alias='point_geom')
    source: str | NoneOrNan = Field(alias='Source')
    media_url: str | NoneOrNan = Field(alias='Media URL')
    bos_2012: float | NoneOrNan = Field(alias='BOS_2012')
    data_as_of: NoneOrNan[datetime] = Field(alias='data_as_of')
    data_loaded_at: NoneOrNan[datetime] = Field(alias='data_loaded_at')

