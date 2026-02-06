#!/bin/bash
set -e

VERSION=7.0.31
TAR_NAME=xproto-${VERSION}.tar.gz
URL=https://www.x.org/releases/individual/proto/${TAR_NAME}

mkdir -p source
cd source

if [ ! -f "$TAR_NAME" ]; then
    echo "⬇️ Downloading xproto ${VERSION}"
    wget "$URL"
fi

if [ ! -d "xproto-${VERSION}" ]; then
    echo "📦 Extracting..."
    tar -xzf "$TAR_NAME"
fi

echo "✅ xproto source ready at source/xproto-${VERSION}"

