cmake_minimum_required(VERSION 3.0.2)
project(actions_pkg)
find_package(catkin REQUIRED COMPONENTS
  rospy
  actionlib
  actionlib_msgs
  geometry_msgs
)
add_action_files(
  FILES
  DiffBot.action
)
generate_messages(
  DEPENDENCIES
  actionlib_msgs
)
catkin_package(
  CATKIN_DEPENDS rospy actionlib actionlib_msgs geometry_msgs
)
include_directories(
  ${catkin_INCLUDE_DIRS}
)
