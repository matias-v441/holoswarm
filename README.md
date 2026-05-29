# Holoswarm setup
## Build
1. Make sure to have docker: 
```bash
bash <(curl -fsSL https://raw.githubusercontent.com/ctu-mrs/mrs_docker/master/install/install_docker_ubuntu.sh
```
2. Build the image of dependencies locally `images/iroc-build-env/build.sh`.
3. Clone and build holoswarm: 
```bash
git submodule update --init --recursive
./compose/build.sh
```
## Usage
```bash
cd compose
./sim/up.sh ; ./uav11/up.sh
./connect.sh uav11 
```
- [lazydocker](https://github.com/jesseduffield/lazydocker) / [oxker](https://github.com/mrjackwills/oxker) for monitoring / managing
- `client/` for remote sessions
