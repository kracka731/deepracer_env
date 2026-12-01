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

if [ -e ${OVERLAY_WS} ]; then
    pushd ${OVERLAY_WS} || exit
        echo "Building ROS 2 workspace..."
        sudo apt update -qq >/dev/null 2>&1 || true
        rosdep update --rosdistro=${ROS_DISTRO}
        rosdep install --from-paths src --ignore-src -r -y #>/dev/null 2>&1 || true
        colcon build --symlink-install  #>/dev/null 2>&1  || true
        export GAZEBO_RESOURCE_PATH=/usr/share/gazebo-11:{$GAZEBO_RESOURCE_PATH}
    popd || exit
    source ${OVERLAY_WS}/install/setup.bash
else
    echo "Error: ROS 2 workspace not found at ${OVERLAY_WS}."
fi

exec "$@" # replace current process with new process given by command line parameters
