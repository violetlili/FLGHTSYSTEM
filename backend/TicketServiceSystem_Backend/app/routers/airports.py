from fastapi import APIRouter, Query, HTTPException
from typing import List, Set
from app.database.models import Route
import logging

router = APIRouter(
    tags=["airports"],
)
logger = logging.getLogger(__name__)

@router.get("/suggest", response_model=List[str])
async def suggest_airports(q: str = Query(..., min_length=1)):
    """根据用户输入提供机场名称建议，数据源为航线表中的城市。"""
    try:
        routes = Route.get_all()
        logger.info(f"Fetched {len(routes)} routes from database.")
        # logger.debug(f"Routes data: {routes}") # 取消注释以查看详细数据
        if not routes:
            return []

        departure_cities = {route.departure_city for route in routes}
        arrival_cities = {route.arrival_city for route in routes}
        all_cities: Set[str] = departure_cities.union(arrival_cities)

        suggestions = [city for city in all_cities if q.lower() in city.lower()]

        logger.info(f"Found {len(suggestions)} suggestions for query '{q}'.")
        return suggestions[:10]
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取机场建议失败: {e}")