#!/bin/bash
set -e # stops script / shell execution if there's an error
# set -x # turn on debug. +x to turn off debug

source /opt/ros/${ROS_DISTRO}/setup.bash

# Source workspace (deepracer) if built
if [ -f ${UNDERLAY_WS}/install/setup.bash ]
then 
    export GAZEBO_RESOURCE_PATH=/usr/share/gazebo-11:{$GAZEBO_RESOURCE_PATH}
    source ${UNDERLAY_WS}/install/setup.bash
fi

if [ -e ${UNDERLAY_WS} ]; then
    pushd ${UNDERLAY_WS} || exit
        echo "Building ROS 2 workspace..."
        rosdep update 
        source /opt/ros/${ROS_DISTRO}/setup.bash && \
            rosdep install --rosdistro=${ROS_DISTRO} -i -r -y --from-paths . 
        source /opt/ros/${ROS_DISTRO}/setup.bash && \
            colcon build --symlink-install
        export GAZEBO_RESOURCE_PATH=/usr/share/gazebo-11:{$GAZEBO_RESOURCE_PATH}
        echo "source ${UNDERLAY_WS}/install/setup.bash" >> /home/$USERNAME/.bashrc
        source ${UNDERLAY_WS}/install/setup.bash
        
        # sudo apt update -qq >/dev/null 2>&1 || true
        # rosdep install --from-paths src --ignore-src -r -y >/dev/null 2>&1 || true
        # colcon build --symlink-install  >/dev/null 2>&1  || true
    popd || exit
    # source ${OVERLAY_WS}/install/setup.bash
else
    echo "Error: ROS 2 workspace not found at ${UNDERLAY_WS}."
fi

exec "$@" # replace current process with new process given by command line parameters
