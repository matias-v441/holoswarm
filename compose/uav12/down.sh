cd "$(dirname "$0")"
#xhost -local:docker

docker compose \
 -f ../compose.uav.yaml \
 --env-file ./stack.env \
 down -v --remove-orphans --timeout 1
docker network prune -f
