cmake_minimum_required(VERSION 3.20)
project(phase6_cpp_pipeline LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

add_executable(phase6_alignment
    main.cpp
    pipeline.cpp
)

