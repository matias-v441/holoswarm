cd "$(dirname "$0")"

DATE=$(date +%Y-%m-%d_%H-%M-%S)
SHA=$(git rev-parse --short HEAD)

docker build \
 --build-arg MRS_UAV_SYSTEM_VERSION=stable \
 -t iroc-build-env:$DATE-$SHA \
 -t iroc-build-env:$SHA \
 -t iroc-build-env:dev \
 .
