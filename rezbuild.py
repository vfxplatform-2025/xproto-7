# rezbuild.py
# -*- coding: utf-8 -*-
import os
import sys
import shutil
import subprocess

def run_cmd(cmd, cwd=None):
    print(f"[RUN] {cmd}")
    subprocess.run(cmd, shell=True, cwd=cwd, check=True)

def clean_src_dir(src_dir):
    """소스 트리 깨끗이: make distclean"""
    if os.path.isdir(src_dir):
        print(f"🧹 Distclean in source: {src_dir}")
        subprocess.run("make distclean", shell=True, cwd=src_dir, check=False)

def clean_build_dir(build_path):
    """build_path 내부만 삭제하되, build.rxt 마커는 보존"""
    if os.path.isdir(build_path):
        print(f"🧹 Cleaning build dir (preserve build.rxt): {build_path}")
        for item in os.listdir(build_path):
            if item.endswith(".rxt"):
                continue
            p = os.path.join(build_path, item)
            if os.path.isdir(p):
                shutil.rmtree(p)
            else:
                os.remove(p)
    else:
        os.makedirs(build_path, exist_ok=True)

def clean_install_dir(install_path):
    """install_path 전체 삭제"""
    if os.path.isdir(install_path):
        print(f"🧹 Removing install dir: {install_path}")
        shutil.rmtree(install_path, ignore_errors=True)

def ensure_source(version, source_path):
    """소스가 없으면 get_source.sh 실행"""
    src = os.path.join(source_path, "source", f"xproto-{version}")
    if not os.path.isdir(src):
        print(f"🔁 Source missing: {src}, running get_source.sh")
        run_cmd(f"bash {os.path.join(source_path, 'get_source.sh')}", cwd=source_path)
    else:
        print(f"✅ Source present: {src}")
    return src

def copy_package_py(source_path, install_path):
    pkg = os.path.join(source_path, "package.py")
    dst = os.path.join(install_path, "package.py")
    if os.path.isfile(pkg):
        print(f"📄 Copying package.py → {dst}")
        shutil.copy(pkg, dst)

def write_build_marker(build_path):
    marker = os.path.join(build_path, "build.rxt")
    print(f"📝 Touching build marker: {marker}")
    open(marker, "a").close()

def build(source_path, build_path, install_path, targets):
    version = os.environ.get("REZ_BUILD_PROJECT_VERSION", "7.0.31")
    src_dir = ensure_source(version, source_path)

    # 1) 소스 내 distclean
    clean_src_dir(src_dir)

    # 2) install 모드라면 고정 경로로 override
    if "install" in targets:
        install_root = f"/core/Linux/APPZ/packages/xproto/{version}"
        clean_install_dir(install_root)
    else:
        install_root = install_path

    # 3) build 디렉터리 준비
    clean_build_dir(build_path)
    os.makedirs(build_path, exist_ok=True)

    # 4) out-of-source configure & build
    os.chdir(build_path)
    run_cmd(f"{src_dir}/configure --prefix={install_root}")
    run_cmd("make -j$(nproc)")

    # 5) install & 후처리
    if "install" in targets:
        run_cmd("make install")
        copy_package_py(source_path, install_root)

    # 6) 빌드 마커
    write_build_marker(build_path)
    print(f"✅ xproto {version} build & install completed: {install_root}")

if __name__ == "__main__":
    build(
        source_path  = os.environ["REZ_BUILD_SOURCE_PATH"],
        build_path   = os.environ["REZ_BUILD_PATH"],
        install_path = os.environ["REZ_BUILD_INSTALL_PATH"],
        targets      = sys.argv[1:]
    )

