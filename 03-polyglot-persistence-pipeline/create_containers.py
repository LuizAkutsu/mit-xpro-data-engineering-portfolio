"""Alternative to docker-compose: provision the four databases with the Docker CLI.

    python create_containers.py            # create all
    python create_containers.py mysql      # create one
"""
import os
import subprocess
import sys

PASSWORD = os.environ.get("MYSQL_PASSWORD", "change-me")

CONTAINERS = {
    "mysql": ["docker", "run", "-d", "--name", "pp_mysql", "-p", "3306:3306",
              "-e", f"MYSQL_ROOT_PASSWORD={PASSWORD}", "-e", "MYSQL_DATABASE=pluto", "mysql:8.0"],
    "mongo": ["docker", "run", "-d", "--name", "pp_mongo", "-p", "27017:27017", "mongo:7"],
    "redis": ["docker", "run", "-d", "--name", "pp_redis", "-p", "6379:6379", "redis:7"],
    "cassandra": ["docker", "run", "-d", "--name", "pp_cassandra", "-p", "9042:9042", "cassandra:4.1"],
}


def create(name):
    ok = subprocess.run(CONTAINERS[name]).returncode == 0
    print(f"{'Created' if ok else 'Failed to create'} {name} container")


if __name__ == "__main__":
    for name in (sys.argv[1:] or CONTAINERS):
        create(name)
