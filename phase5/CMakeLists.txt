cmake_minimum_required(VERSION 3.20)
project(phase5_onnxruntime_cpp LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

if(NOT DEFINED onnxruntime_ROOT)
    message(FATAL_ERROR "Set -Donnxruntime_ROOT=C:/path/to/onnxruntime")
endif()

add_executable(ort_fixed_input 01_ort_fixed_input.cpp)

target_include_directories(ort_fixed_input PRIVATE
    "${onnxruntime_ROOT}/include"
)

target_link_directories(ort_fixed_input PRIVATE
    "${onnxruntime_ROOT}/lib"
)

target_link_libraries(ort_fixed_input PRIVATE onnxruntime)

if(WIN32)
    add_custom_command(TARGET ort_fixed_input POST_BUILD
        COMMAND ${CMAKE_COMMAND} -E copy_if_different
            "${onnxruntime_ROOT}/bin/onnxruntime.dll"
            "$<TARGET_FILE_DIR:ort_fixed_input>/onnxruntime.dll"
        COMMENT "Copying onnxruntime.dll next to executable"
    )
endif()
