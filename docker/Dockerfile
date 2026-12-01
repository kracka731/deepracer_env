# syntax=docker/dockerfile:1
ARG ROS_DISTRO=foxy
ARG UNDERLAY_WS=/home/deepracer_ws
ARG OVERLAY_WS=/home/dev_ws

## Source Image - Official ROS Image
FROM ros:${ROS_DISTRO} as base
ENV ROS_DISTRO=${ROS_DISTRO}
SHELL ["/bin/bash", "-c"]

# Dev container arguments 
ARG USERNAME=kasia
ARG USER_UID=1000
ARG USER_GID=$USER_UID

# Create the user
RUN groupadd --gid $USER_GID $USERNAME
RUN useradd --uid $USER_UID --gid $USER_GID -m $USERNAME

# Add sudo support
RUN apt-get -y update
RUN apt-get install -y sudo
RUN echo $USERNAME ALL=\(root\) NOPASSWD:ALL > /etc/sudoers.d/$USERNAME
RUN chmod 0440 /etc/sudoers.d/$USERNAME
RUN apt-get update && apt-get upgrade -y

# Install a few important dependencies
RUN apt-get install -y \
    # ament-cmake \
    ccls \
    python3 \
    python3-colcon-common-extensions \
    python3-pip \
    vim \
    clang \
    clang-format \
    clang-tidy 
RUN apt-get install -y ros-${ROS_DISTRO}-turtlesim \
    ros-${ROS_DISTRO}-rqt*

# Install Gazebo + Nav2
RUN apt-get install -y \
    ros-${ROS_DISTRO}-gazebo-ros-pkgs \
    ros-${ROS_DISTRO}-gazebo-ros2-control \
    ros-${ROS_DISTRO}-ros2-control \
    ros-${ROS_DISTRO}-ros2-controllers \
    ros-${ROS_DISTRO}-robot-localization \
    ros-${ROS_DISTRO}-navigation2 \
    ros-${ROS_DISTRO}-nav2-bringup \
    ros-${ROS_DISTRO}-robot-state-publisher \
    ros-${ROS_DISTRO}-joint-state-publisher \
    ros-${ROS_DISTRO}-joint-state-publisher-gui \
    ros-${ROS_DISTRO}-xacro \
    ros-${ROS_DISTRO}-teleop-twist-keyboard \
    ros-${ROS_DISTRO}-rviz2 \
    ros-${ROS_DISTRO}-tf-transformations \
    ros-${ROS_DISTRO}-ompl

RUN apt-get install -y \
    joint-state-publisher \
    joint-state-publisher-gui

# Install DeepRacer dependencies
RUN apt-get -y update
RUN apt install -y python3-rosinstall python3-rosdep
RUN rosdep update

RUN echo "source /opt/ros/${ROS_DISTRO}/setup.bash" >> /home/$USERNAME/.bashrc
ENV SHELL /bin/bash

# Set the default user
USER $USERNAME 
CMD ["/bin/bash"]