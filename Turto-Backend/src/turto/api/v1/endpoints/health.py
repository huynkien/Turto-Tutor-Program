from fastapi import APIRouter, Depends
from datetime import datetime
from turto.infrastructure.database.connection import check_database_connection
from turto.api.v1.schemas.health_schema import HealthResponse
router = APIRouter()


@router.get(
    "/health", 
    response_model=HealthResponse,
    summary="Health Check",
    description="""
    Kiểm tra tình trạng sức khỏe của hệ thống.
    
    **Kiểm tra:**
    - Trạng thái API server
    - Kết nối database MongoDB
    - Thời gian phản hồi
    """
)
def health_check():
    """
    Endpoint để kiểm tra tình trạng của ứng dụng.
    """
    # Kiểm tra database
    db_status = "connected" if check_database_connection() else "disconnected"
    overall_status = "ok" if db_status == "connected" else "error"
    
    return HealthResponse(
        status=overall_status,
        timestamp=datetime.utcnow().isoformat(),
        version="1.0.0",
        database={
            "status": db_status,
            "type": "MongoDB" #Hệ thống hiện tại dang sử dụng MongoDB nên mặc định luôn là MongoDB
        }
    )

