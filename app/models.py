from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class AttackLog(BaseModel):
    id: int
    timestamp: datetime
    source_ip: str | None
    country: str | None
    method: str
    path: str
    query_string: str | None
    headers: dict[str, str]
    user_agent: str | None
    body: str | None
    status_code: int | None
    honeypot_id: int
    cve_ids: list[str]
    scanner_type: str


class DateRange(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    from_: datetime | None = Field(default=None, alias="from")
    to: datetime | None = None


class SummaryResponse(BaseModel):
    total_attacks: int
    unique_source_ips: int
    unique_countries: int
    date_range: DateRange
    handled_count: int
    unhandled_count: int
    coverage_ratio: float
    top_country: str | None
    top_scanner: str | None
    top_path: str | None
    attacks_per_day_avg: float
    cve_ids: list[str]


class AttackListItem(BaseModel):
    id: int
    timestamp: datetime
    source_ip: str | None
    country: str | None
    method: str
    path: str
    query_string: str | None
    headers: dict[str, str]
    user_agent: str | None
    body: str | None
    status_code: int | None
    scanner_type: str
    cve_ids: list[str]


class PageInfoModel(BaseModel):
    number: int
    size: int
    total_elements: int
    total_pages: int


class AttacksListResponse(BaseModel):
    content: list[AttackListItem]
    page: PageInfoModel


class CountryStat(BaseModel):
    country_code: str
    country_name: str
    count: int
    percentage: float
    unique_ips: int
    top_scanner: str | None
    top_path: str | None


class GeoResponse(BaseModel):
    total_filtered: int
    countries: list[CountryStat]


class TimelineBucket(BaseModel):
    timestamp: datetime
    count: int
    handled: int
    unhandled: int


class TimelineResponse(BaseModel):
    granularity: str
    total_filtered: int
    buckets: list[TimelineBucket]


class PathStat(BaseModel):
    path: str
    count: int
    percentage: float
    methods: list[str]
    status_codes: list[int]
    top_country: str | None


class PathsResponse(BaseModel):
    total_filtered: int
    unique_paths: int
    paths: list[PathStat]


class ScannerStat(BaseModel):
    scanner: str
    count: int
    percentage: float
    unique_ips: int
    top_country: str | None
    top_paths: list[str]


class ScannersResponse(BaseModel):
    total_filtered: int
    scanner_types: list[ScannerStat]


class HeatmapCell(BaseModel):
    day: int
    day_name: str
    hour: int
    count: int


class HeatmapResponse(BaseModel):
    total_filtered: int
    cells: list[HeatmapCell]
