cd "$(dirname "$0")"
mkdir -p _logs
#xhost +local:docker

docker compose \
 -f ../compose.uav.host.yaml \
 --env-file ./stack.env \
 up -d
