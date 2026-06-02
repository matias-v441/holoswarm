cd "$(dirname "$0")"

docker compose \
 -f compose.build.yaml \
 run --rm builder
