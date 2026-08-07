#!/bin/bash
set -e

VERSION=2024.1
TAR_NAME=xorgproto-${VERSION}.tar.xz
URL=https://www.x.org/releases/individual/proto/${TAR_NAME}
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SOURCE_DIR="${SCRIPT_DIR}/source"
LOCAL_CACHE="${SCRIPT_DIR}/../../xorgproto/2024.1/source"

mkdir -p "${SOURCE_DIR}"
cd "${SOURCE_DIR}"

if [ ! -f "$TAR_NAME" ]; then
    if [ -f "${LOCAL_CACHE}/${TAR_NAME}" ]; then
        echo "Using local cached ${TAR_NAME}"
        cp "${LOCAL_CACHE}/${TAR_NAME}" .
    else
        echo "Downloading xorgproto ${VERSION}"
        wget "$URL"
    fi
fi

if [ ! -d "xorgproto-${VERSION}" ]; then
    if [ -d "${LOCAL_CACHE}/xorgproto-${VERSION}" ]; then
        echo "Using local cached xorgproto-${VERSION}"
        cp -a "${LOCAL_CACHE}/xorgproto-${VERSION}" .
    else
        echo "Extracting..."
        tar -xf "$TAR_NAME"
    fi
fi

echo "xorgproto source ready at source/xorgproto-${VERSION}"
