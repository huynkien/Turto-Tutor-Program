from pydantic import BaseModel, Field


class HealthResponse(BaseModel):
    """Response model cho health check"""
    status: str = Field(..., description="Trạng thái tổng quan của hệ thống", example="ok")
    timestamp: str = Field(..., description="Thời gian kiểm tra", example="2024-01-01T00:00:00")
    version: str = Field(..., description="Phiên bản API", example="1.0.0")
    database: dict = Field(..., description="Trạng thái database")
    
    class Config:
        json_schema_extra = {
            "example": {
                "status": "ok",
                "timestamp": "2024-01-01T00:00:00",
                "version": "1.0.0",
                "database": {
                    "status": "connected",
                    "type": "MongoDB"
                }
            }
        }