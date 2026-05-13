from fastapi import APIRouter, Depends
from typing import List
from app.services.dataset_loader import DatasetLoader

router = APIRouter(prefix="/api/roles", tags=["roles"])

def get_dataset_loader():
    from main import dataset_loader
    return dataset_loader

@router.get("/", response_model=List[str])
async def get_roles(dataset: DatasetLoader = Depends(get_dataset_loader)):
    """
    Get all available roles
    """
    return dataset.get_all_roles()

@router.get("/levels", response_model=List[str])
async def get_levels(dataset: DatasetLoader = Depends(get_dataset_loader)):
    """
    Get all difficulty levels
    """
    return dataset.get_all_levels()

@router.get("/domains", response_model=List[str])
async def get_domains(dataset: DatasetLoader = Depends(get_dataset_loader)):
    """
    Get all domains
    """
    return dataset.get_all_domains()
