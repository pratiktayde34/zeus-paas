import subprocess

def run_container(name: str, port: int, image: str = "nginx"):
    subprocess.run(
        [
            "docker",
            "run",
            "-d",
            "--name",
            name,
            "-p",
            f"{port}:80",
            image
        ],
        check=True
    )


def stop_container(name: str):
    subprocess.run(["docker", "rm", "-f", name], check=True)