cd "$(dirname "$0")"
mkdir -p _logs

docker compose \
 -f compose.host.yaml \
 --env-file ./stack.env \
 up -d
