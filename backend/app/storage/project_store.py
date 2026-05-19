import os
import json

from app.core.config import PLATFORM_DATA_PATH


PROJECTS_PATH = os.path.join(PLATFORM_DATA_PATH, "projects")


def get_all_projects():
    projects = []

    if not os.path.exists(PROJECTS_PATH):
        return projects

    for project_id in os.listdir(PROJECTS_PATH):
        project_dir = os.path.join(PROJECTS_PATH, project_id)

        if not os.path.isdir(project_dir):
            continue

        metadata_path = os.path.join(project_dir, "metadata.json")

        if not os.path.exists(metadata_path):
            continue

        try:
            with open(metadata_path, "r") as f:
                data = json.load(f)
                projects.append(data)
        except Exception:
            # skip corrupted files
            continue

    return projects

def get_project_by_id(project_id: str):
    project_dir = os.path.join(PROJECTS_PATH, project_id)

    if not os.path.exists(project_dir):
        return None

    metadata_path = os.path.join(project_dir, "metadata.json")

    if not os.path.exists(metadata_path):
        return None

    try:
        with open(metadata_path, "r") as f:
            return json.load(f)
    except Exception:
        return None
    
def update_project_metadata(project_id: str, updates: dict):
    project_dir = os.path.join(PROJECTS_PATH, project_id)

    metadata_path = os.path.join(project_dir, "metadata.json")

    if not os.path.exists(metadata_path):
        raise Exception("Project metadata not found")

    try:
        with open(metadata_path, "r") as f:
            data = json.load(f)

        # merge updates
        for key, value in updates.items():
            data[key] = value

        with open(metadata_path, "w") as f:
            json.dump(data, f, indent=2)

        return data

    except Exception as e:
        raise Exception(f"Failed to update metadata: {e}")
    
def get_project_by_owner_and_name(owner_id: str, name: str):
    if not os.path.exists(PROJECTS_PATH):
        return None

    for project_id in os.listdir(PROJECTS_PATH):
        project_dir = os.path.join(PROJECTS_PATH, project_id)

        if not os.path.isdir(project_dir):
            continue

        metadata_path = os.path.join(project_dir, "metadata.json")

        if not os.path.exists(metadata_path):
            continue

        try:
            with open(metadata_path, "r") as f:
                data = json.load(f)

                if data.get("owner_id") == owner_id and data.get("name") == name:
                    return data

        except Exception:
            continue

    return None