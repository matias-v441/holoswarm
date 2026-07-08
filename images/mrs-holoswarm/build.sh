cd "$(dirname "$0")"

DATE=$(date +%Y-%m-%d_%H-%M-%S)
SHA=$(git rev-parse --short HEAD)

docker build \
 -f ./Dockerfile \
 -t mrs-holoswarm:$DATE-$SHA \
 -t mrs-holoswarm:$SHA \
 -t mrs-holoswarm:latest \
 ../../
