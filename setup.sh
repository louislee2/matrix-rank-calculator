#!/bin/bash
echo "🚀 开始配置Android开发环境..."

# 更新系统
sudo apt-get update

# 安装依赖
echo "📦 安装构建依赖..."
sudo apt-get install -y \
    git \
    zip \
    unzip \
    openjdk-17-jdk \
    python3-pip \
    autoconf \
    libtool \
    pkg-config \
    zlib1g-dev \
    libncurses5-dev \
    libncursesw5-dev \
    libtinfo5 \
    cmake \
    libffi-dev \
    libssl-dev \
    build-essential \
    ccache

# 升级pip
echo "🔧 安装Python构建工具..."
pip3 install --upgrade pip
pip3 install --upgrade cython
pip3 install --upgrade buildozer

echo "✅ 环境配置完成！"
echo "📱 现在可以运行: buildozer android debug"
