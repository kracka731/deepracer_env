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
    ros-${ROS_DISTRO}-tf-transformations

RUN apt-get install -y \
    joint-state-publisher \
    joint-state-publisher-gui

# Install DeepRacer dependencies
RUN apt-get -y update
RUN apt install -y python3-rosinstall python3-rosdep
RUN rosdep update

RUN echo "source /opt/ros/${ROS_DISTRO}/setup.bash" >> /home/$USERNAME/.bashrc
ENV SHELL /bin/bash


######################################################################################

COPY docker/build_deepracer.sh /home/$USERNAME/
RUN sudo chmod +x /home/$USERNAME/build_deepracer.sh

COPY docker/build_dev.sh /home/$USERNAME/
RUN sudo chmod +x /home/$USERNAME/build_dev.sh

## Create Underlay (DeepRacer packages)
# FROM base as underlay
# copy ROS2 DeepRacer packages into the container 
# WORKDIR ${UNDERLAY_WS}/src
# COPY deepracer_pkgs/ /home/$USERNAME/deepracer_ws/src/

# build colcon workspace
# WORKDIR /home/$USERNAME/deepracer_ws/
# RUN rosdep update
# # Follow setup instructions from aws-deepracer/aws-deepracer github: 
# RUN source /opt/ros/${ROS_DISTRO}/setup.bash && \
#     rosdep install -i -r -y --from-paths . 
# RUN source /opt/ros/${ROS_DISTRO}/setup.bash && \
#     colcon build --symlink-install
# # Source DeepRacer Overlay
# RUN export GAZEBO_RESOURCE_PATH=/usr/share/gazebo-11:{$GAZEBO_RESOURCE_PATH}
# # RUN . /usr/share/gazebo-11/setup.sh
# RUN echo "source /home/$USERNAME/deepracer_ws/install/setup.bash" >> /home/$USERNAME/.bashrc

# Set the default user
USER $USERNAME 

# Set up entrypoint 
# WORKDIR /home/$USERNAME/dev_ws/
# COPY docker/ros_entrypoint.sh /ros_entrypoint.sh
# RUN sudo chmod +x /ros_entrypoint.sh
# SHELL ["/bin/bash", "-c"]

# ENTRYPOINT [ "/ros_entrypoint.sh" ]
CMD ["/bin/bash"]