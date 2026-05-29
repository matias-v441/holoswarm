cd "$(dirname "$0")"

./build.sh
./network.sh

export BUILD_CONFIGS=true 

./uav11/up.sh
./uav12/up.sh
./ground/up.sh
./host/up.sh
