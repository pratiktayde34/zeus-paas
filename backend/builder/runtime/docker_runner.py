import subprocess

def run_container(
    name: str,
    port: int,
    source_path: str,
    image: str = "nginx"
):
    
    docker_command = [
    "docker",
    "run",
    "-d",
    "--name",
    name,
    "-p",
    f"{port}:80",
    "-v",
    f"{source_path}:/usr/share/nginx/html:ro",
    image
    ]

    print("DOCKER COMMAND:")
    print(docker_command)

    
    subprocess.run(
        [
            "docker",
            "run",
            "-d",
            "--name",
            name,
            "-p",
            f"{port}:80",

            "-v",
            f"{source_path}:/usr/share/nginx/html:ro",

            image
        ],
        check=True
    )


def stop_container(name: str):
    subprocess.run(["docker", "rm", "-f", name], check=True)