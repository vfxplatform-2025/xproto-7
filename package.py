# package.py
# -*- coding: utf-8 -*-

name        = "xproto"
version     = "7.0.33"
authors     = ["X.Org Foundation"]
description = "X11 Protocol headers provided by xorgproto 2024.1"

build_requires = [
    "gcc-11.5.0",
    "meson-1.3.0",
]

# install 단계에서 rezbuild.py 실행
build_command = "python {root}/rezbuild.py install"

def commands():
    env.PATH.prepend("{root}/bin")
    env.PKG_CONFIG_PATH.prepend("{root}/share/pkgconfig")
    env.C_INCLUDE_PATH.prepend("{root}/include")
    env.CPLUS_INCLUDE_PATH.prepend("{root}/include")
