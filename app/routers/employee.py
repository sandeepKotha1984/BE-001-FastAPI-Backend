from fastapi import APIRouter

router = APIRouter()

@router.get("/employees")
async def get_employee():
    return {
        "list of employees"
    }