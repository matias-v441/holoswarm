# Holoswarm setup
## Build
1. Install docker: 
```bash
bash <(curl -fsSL https://raw.githubusercontent.com/ctu-mrs/mrs_docker/master/install/install_docker_ubuntu.sh)
```
2. Get the build environment with iroc packages:
```bash
docker pull matbii/iroc-build-env:dev
#-- or --
./images/iroc-build-env/build.sh
# Then in compose/**/stack.env files: IROC_DEV_IMAGE=iroc-build-env:dev 
```
3. Clone and build holoswarm: 
```bash
git submodule update --init --recursive --remote
./compose/build.sh matbii/iroc-build-env:dev
```
## Usage
```bash
cd compose
./sim/up.sh ; ./uav11/up.sh
./connect.sh uav11 
```
- [lazydocker](https://github.com/jesseduffield/lazydocker) / [oxker](https://github.com/mrjackwills/oxker) for monitoring / managing
- `client/` for remote sessions
