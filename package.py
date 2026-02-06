# package.py
# -*- coding: utf-8 -*-

name        = "xproto"
version     = "7.0.31"
authors     = ["X.Org Foundation"]
description = "X11 Protocol headers"

# 순수 C/Autotools 프로젝트라 Python 불필요
build_requires = [
    "gcc-11.5.0",
]

# install 단계에서 rezbuild.py 실행
build_command = "python {root}/rezbuild.py install"

def commands():
    # 빌드/런타임 환경 설정
    env.PATH.prepend("{root}/bin")
    env.LD_LIBRARY_PATH.prepend("{root}/lib")
    env.PKG_CONFIG_PATH.prepend("{root}/lib/pkgconfig")
    env.LIBRARY_PATH.append("{root}/lib")

