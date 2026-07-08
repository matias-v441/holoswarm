FROM matbii/iroc-build-env:dev AS build-env

SHELL ["/bin/bash", "-o", "pipefail", "-c"]

ENV DEBIAN_FRONTEND=noninteractive 

ENV WORKSPACE=/etc/docker/holoswarm

WORKDIR ${WORKSPACE}

COPY src ./src

RUN . /opt/ros/jazzy/setup.sh \
&& . ${IROC_WORKSPACE}/install/setup.bash \
&& colcon build --symlink-install --packages-select \
iroc_mission_handler \
iroc_fleet_manager \
iroc_bridge

COPY config ./config/private

COPY scripts ./scripts

ENTRYPOINT ["/bin/bash", "-c", ". /opt/ros/jazzy/setup.sh && . ${IROC_WORKSPACE}/install/setup.bash && . ${WORKSPACE}/install/setup.bash && exec \"$@\"", "--"]

CMD ["bash"]
