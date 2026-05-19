import os
from app.services.project_service import get_project, update_project
from builder.utils.port_manager import generate_port
from builder.runtime.docker_runner import run_container, stop_container


def deploy_project(project_id: str, force: bool = False):
    project = get_project(project_id)

    deployment = project.get("deployment", {})

    container_name = f"zeus_{project_id}"

    # Case: already running
    if deployment.get("status") == "running":
        if not force:
            raise Exception("Project already deployed. Use force=true to redeploy.")

        # stop existing container
        stop_container(container_name)

    port = generate_port()

    source_path = os.path.join(
        os.getenv("HOST_PATH"),
        "projects",
        project_id,
        "source"
    )
    
    # run new container
    run_container(
        container_name,
        port,
        source_path
    )

    # update metadata
    updated_deployment = {
        "status": "running",
        "container_name": container_name,
        "port": port
    }

    return update_project(project_id, {
        "deployment": updated_deployment
    })