cmake_minimum_required(VERSION 3.20)
project(phase7_timing LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

add_executable(phase7_baseline_timing
    baseline_timing.cpp
    ../phase6/pipeline.cpp
)

target_include_directories(phase7_baseline_timing PRIVATE
    ../phase6
)

