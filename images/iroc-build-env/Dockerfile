# syntax=docker/dockerfile:1.7
ARG MRS_UAV_SYSTEM_VERSION=stable

FROM ctumrs/mrs_uav_system:${MRS_UAV_SYSTEM_VERSION} 

SHELL ["/bin/bash", "-o", "pipefail", "-c"]

ENV DEBIAN_FRONTEND=noninteractive

RUN sudo apt-get update \
  && sudo apt-get install -y --no-install-recommends \
    git \
  && sudo rm -rf /var/lib/apt/lists/*

ENV IROC_WORKSPACE=/etc/docker/iroc

WORKDIR ${IROC_WORKSPACE}

# IROC dependencies
  
RUN git clone --branch feat/system_info https://github.com/fly4future/mrs_msgs.git src/mrs_msgs \
  && cd src/mrs_msgs \
  && git checkout 5cfcaec

RUN . /opt/ros/jazzy/setup.sh \
 && colcon build --symlink-install --packages-select mrs_msgs

RUN git clone --branch ros2 https://github.com/ctu-mrs/mrs_lib.git src/mrs_lib \
  && cd src/mrs_lib \
  && git checkout 0fd8b22 

RUN . /opt/ros/jazzy/setup.sh \
 && colcon build --symlink-install --packages-select mrs_lib

RUN git clone --branch ros2 https://github.com/fly4future/mrs_robot_diagnostics.git src/mrs_robot_diagnostics \
  && cd src/mrs_robot_diagnostics \
  && git checkout 5a7b1ea

RUN . /opt/ros/jazzy/setup.sh \
 && . ./install/setup.bash \
 && colcon build --symlink-install --packages-select mrs_robot_diagnostics

# IROC

RUN git clone --branch master https://github.com/fly4future/iroc_common.git src/iroc_common \
  && cd src/iroc_common \
  && git checkout 19e8e3e
  
RUN . /opt/ros/jazzy/setup.sh \
 && . ./install/setup.bash \
 && colcon build --symlink-install --packages-select iroc_common

RUN sudo apt-get update \
  && sudo apt-get install -y --no-install-recommends \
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
    utm \
    dearpygui 

ENTRYPOINT ["/bin/bash", "-c", ". /opt/ros/jazzy/setup.sh && . ${IROC_WORKSPACE}/install/setup.bash && exec \"$@\"", "--"]

CMD ["bash"]
