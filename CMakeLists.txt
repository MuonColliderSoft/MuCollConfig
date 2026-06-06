cmake_minimum_required(VERSION 3.15)

project(MuCollConfig LANGUAGES CXX)

include(GNUInstallDirs)
include(CTest)

if(BUILD_TESTING)
  add_subdirectory(test)
endif()

install(DIRECTORY ${CMAKE_CURRENT_LIST_DIR}/MuCollConfig/ DESTINATION ${CMAKE_INSTALL_DATADIR}/${CMAKE_PROJECT_NAME})
