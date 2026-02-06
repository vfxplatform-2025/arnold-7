# -*- coding: utf-8 -*-

import os
import sys
import shutil
import subprocess

def run_cmd(cmd, cwd=None):
    print(f"[RUN] {cmd}")
    subprocess.run(cmd, shell=True, cwd=cwd, check=True)

def clean_build_dir(build_path):
    if os.path.exists(build_path):
        print(f"🧹 Cleaning build directory (preserving .rxt/.json): {build_path}")
        for item in os.listdir(build_path):
            if item.endswith(".rxt") or item.endswith(".json"):
                print(f"🔒 Preserving {item}")
                continue
            p = os.path.join(build_path, item)
            if os.path.isdir(p):
                shutil.rmtree(p)
            else:
                os.remove(p)

def clean_install_dir(install_path):
    if os.path.exists(install_path):
        print(f"🧹 Removing install directory: {install_path}")
        shutil.rmtree(install_path)

def ensure_source(version, source_path):
    src = os.path.join(source_path, "source", "Arnold-" + version + "-linux")
    if not os.path.isdir(src):
        print(f"❌ Source not found: {src}")
        sys.exit(1)
    print(f"✅ Source present: {src}")
    return src

def copy_license(src, install_root):
    for fname in ("LICENSE", "COPYRIGHT", "LICENSE.txt"):
        p = os.path.join(src, fname)
        if os.path.isfile(p):
            dst = os.path.join(install_root, fname)
            print(f"📄 Copying {fname} → {dst}")
            shutil.copy(p, dst)
            break

def copy_package_py(source_path, install_path):
    src = os.path.join(source_path, "package.py")
    dst = os.path.join(install_path, "package.py")
    if os.path.isfile(src):
        print(f"📄 Copying package.py → {dst}")
        shutil.copy(src, dst)

def write_build_marker(build_path):
    marker = os.path.join(build_path, "build.rxt")
    print(f"📝 Touching build marker: {marker}")
    open(marker, "a").close()

def build(source_path, build_path, install_path, targets):
    version = os.environ.get("REZ_BUILD_PROJECT_VERSION", "7.4.2.0")
    name    = os.environ.get("REZ_BUILD_PROJECT_NAME", "arnold")
    src     = ensure_source(version, source_path)
    install_root = install_path
    if "install" in targets:
        install_root = f"/core/Linux/APPZ/packages/{name}/{version}"
        clean_install_dir(install_root)

    clean_build_dir(build_path)
    os.makedirs(build_path, exist_ok=True)
    os.makedirs(install_root, exist_ok=True)

    # Copy DevKit files
    print(f"📦 Installing Arnold SDK from {src} to {install_root}")
    for item in os.listdir(src):
        s = os.path.join(src, item)
        d = os.path.join(install_root, item)
        if os.path.isdir(s):
            shutil.copytree(s, d, dirs_exist_ok=True)
        else:
            shutil.copy2(s, d)

    # Copy license and package.py
    copy_license(src, install_root)
    copy_package_py(source_path, install_root)

    # Mark build
    write_build_marker(build_path)
    print(f"✅ Arnold {version} DevKit packaged successfully at {install_root}")

if __name__ == "__main__":
    build(
        source_path  = os.environ["REZ_BUILD_SOURCE_PATH"],
        build_path   = os.environ["REZ_BUILD_PATH"],
        install_path = os.environ["REZ_BUILD_INSTALL_PATH"],
        targets      = sys.argv[1:]
    )

