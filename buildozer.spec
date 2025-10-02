[app]

# 应用标题
title = 矩阵秩计算器

# 包名（必须是唯一的，使用反向域名格式）
package.name = matrixrank

# 包的域名
package.domain = org.example

# 源代码目录
source.dir = .

# 源代码包含的文件
source.include_exts = py,png,jpg,kv,atlas

# 应用版本
version = 1.0

# 应用需求（Python包）
requirements = python3,kivy,numpy

# 支持的Android架构
android.archs = arm64-v8a,armeabi-v7a

# Android权限
android.permissions = INTERNET

# 应用图标（可选，路径相对于source.dir）
#icon.filename = %(source.dir)s/icon.png

# 启动画面（可选）
#presplash.filename = %(source.dir)s/presplash.png

# Android API版本
android.api = 31
android.minapi = 21

# NDK版本
android.ndk = 25b

# 是否接受SDK许可
android.accept_sdk_license = True

# 应用方向（landscape, portrait, all）
orientation = portrait

# 全屏模式
fullscreen = 0

# 日志级别
log_level = 2

# 警告模式
warn_on_root = 1

[buildozer]

# 构建目录
build_dir = ./.buildozer

# 二进制文件输出目录
bin_dir = ./bin
