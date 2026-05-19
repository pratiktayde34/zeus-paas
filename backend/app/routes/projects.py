from fastapi import APIRouter, HTTPException
from app.services.project_service import *
from builder.deploy.deploy_service import deploy_project

router = APIRouter()


@router.post("/projects")
def create_project_route(name: str):
    try:
        project = create_project(name=name)
        return project
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@router.post("/projects/{project_id}/deploy")
def deploy_project_route(project_id: str, force: bool = False):
    try:
        return deploy_project(project_id, force)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
    
@router.get("/projects")
def list_projects_route():
    try:
        return list_projects()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@router.get("/projects/{project_id}")
def get_project_route(project_id: str):
    try:
        return get_project(project_id)
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))
    
@router.get("/projects/{owner_id}/{name}")
def get_project_by_owner_name_route(owner_id: str, name: str):
    try:
        return get_project_by_owner_name(owner_id, name)
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))