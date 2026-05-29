# syntax=docker/dockerfile:1.7
ARG MRS_UAV_SYSTEM_VERSION=stable

FROM ctumrs/mrs_uav_system:${MRS_UAV_SYSTEM_VERSION} 

SHELL ["/bin/bash", "-o", "pipefail", "-c"]

ENV DEBIAN_FRONTEND=noninteractive

RUN sudo apt-get update \
  && sudo apt-get install -y --no-install-recommends \
    git \
    python3-pip \
    ros-jazzy-rosbridge-suite \
  && sudo rm -rf /var/lib/apt/lists/*

RUN curl -L https://download.eclipse.org/zenoh/debian-repo/zenoh-public-key | sudo gpg --dearmor --yes --output /etc/apt/keyrings/zenoh-public-key.gpg \
  && echo "deb [signed-by=/etc/apt/keyrings/zenoh-public-key.gpg] https://download.eclipse.org/zenoh/debian-repo/ /" | sudo tee -a /etc/apt/sources.list > /dev/null \
  && sudo apt-get update \
  && sudo apt-get install zenoh-bridge-ros2dds

# TODO: Also download pyproj transformation grids:
#'https://pyproj4.github.io/pyproj/stable/transformation_grids.html#transformation-grids'

RUN pip3 install --break-system-packages --no-cache-dir \
    pyproj \
    networkx \
    OWSLib \
    pymongo \
    omegaconf \
    utm

WORKDIR /etc/docker/workspace

# IROC dependencies
RUN mkdir -p src \
  && git clone --branch ros2_system_info https://github.com/ctu-mrs/mrs_msgs.git src/mrs_msgs \
  && git clone --branch ros2 https://github.com/fly4future/mrs_lib.git src/mrs_lib \
  && git clone --branch ros2 https://github.com/ctu-mrs/mrs_robot_diagnostics.git src/mrs_robot_diagnostics \
  && git clone --branch master https://github.com/fly4future/iroc_common.git src/iroc_common
