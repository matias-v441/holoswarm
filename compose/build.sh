cd "$(dirname "$0")"

IROC_DEV_IMAGE="${1:-${IROC_DEV_IMAGE:-iroc-build-env:dev}}" docker compose \
 -f compose.build.yaml \
 run --rm builder
