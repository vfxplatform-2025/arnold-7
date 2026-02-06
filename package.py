# -*- coding: utf-8 -*-
name        = "arnold"

version     = "7.4.2.0"

authors     = ["Autodesk"]

description = "Autodesk Arnold 7.4.2.0 DevKit packaging"

requires       = [ ]

build_requires = [ ]

variants       = []

build_command = "python {root}/rezbuild.py {install}"

def commands():
    # Point to the top of the DevKit
    env.ARNOLD_ROOT = "{root}"
    # Expose the SDK binaries and libraries
    env.PATH.prepend("{root}/bin")
    env.LD_LIBRARY_PATH.prepend("{root}/bin")  # Arnold libs are in bin/
    # Arnold Python bindings
    env.PYTHONPATH.prepend("{root}/python")
    # Arnold plugins
    env.ARNOLD_PLUGIN_PATH.prepend("{root}/plugins")
    # Allow CMake to find Arnold headers & libs
    env.CMAKE_PREFIX_PATH.prepend("{root}")

