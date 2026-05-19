import os
import json
import uuid
from datetime import datetime
from app.storage.project_store import *
from app.core.config import PLATFORM_DATA_PATH


def generate_project_id():
    return f"p_{uuid.uuid4().hex[:8]}"


def create_project(name: str, owner_id: str = "local"):
    
    name = name.strip().lower()
    
    existing = get_project_by_owner_and_name(owner_id, name)

    if existing:
        raise Exception("Project with this name already exists for this user")
    
    project_id = generate_project_id()

    project_path = os.path.join(PLATFORM_DATA_PATH, "projects", project_id)

    # Create main project directory
    os.makedirs(project_path, exist_ok=False)

    # Create subdirectories
    src_path = os.path.join(project_path, "source")
    os.makedirs(src_path)
    os.makedirs(os.path.join(project_path, "build"))
    
    # Metadata
    metadata = {
        "id": project_id,
        "name": name,
        "owner_id": owner_id,
        "owner_username": owner_id,  # temporary same value

        "status": "created",
        "created_at": datetime.utcnow().isoformat(),

        "deployment": {
            "status": "not_deployed",
            "container_name": None,
            "port": None
        }
    }

    metadata_path = os.path.join(project_path, "metadata.json")

    with open(metadata_path, "w") as f:
        json.dump(metadata, f, indent=2)
        
    index_path = os.path.join(src_path, "index.html")
    html_template = f"""
        <html>
            <head>
                <title>{name}</title>
            </head>
            <body>
                <h1>Hello! If you are reading this, then your project is successfully initialized</h1>
                <p>Project: {name}</p>
                <p>Project ID: {project_id}</p>
            </body>
        </html>
        """

    with open(index_path, "w") as f:
        f.write(html_template)

    return metadata

def list_projects():
    return get_all_projects()

def get_project(project_id: str):
    project = get_project_by_id(project_id)

    if not project:
        raise Exception("Project not found")

    return project

def update_project(project_id: str, updates: dict):
    return update_project_metadata(project_id, updates)

def get_project_by_owner_name(owner_id: str, name: str):
    project = get_project_by_owner_and_name(owner_id, name)

    if not project:
        raise Exception("Project not found")

    return project