cmake_minimum_required(VERSION 3.8)
project(fleet_system)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

# dependencies
find_package(ament_cmake REQUIRED)
find_package(ament_cmake_python REQUIRED)
find_package(rosidl_default_generators REQUIRED)
find_package(rosidl_default_runtime REQUIRED)

# generate messages and services
rosidl_generate_interfaces(${PROJECT_NAME}
  "msg/VehiclePosition.msg"
  "msg/VehicleState.msg"
  "srv/RequestTask.srv"
  "srv/RequestMove.srv"
)
# export interface runtime dependency
ament_export_dependencies(rosidl_default_runtime)

ament_package()