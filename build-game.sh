#!/bin/bash
export PATH=/opt/bananative-env/bin:/opt/dotnet:/opt/peanuts-work/android-sdk/platform-tools:$PATH
export ANDROID_HOME=/opt/peanuts-work/android-sdk ANDROID_SDK_ROOT=/opt/peanuts-work/android-sdk
export JAVA_HOME=/usr/lib/jvm/java-21-openjdk-amd64
export PEANUTS_PYTHON=/opt/bananative-env/bin/python
cd /opt/peanuts-work/peanuts-duo-fullscreen
scripts/peanuts-build.sh "/home/gabrie/Downloads/Rhythm Heaven Groove/[0100D9F01D474000][US][v0].xci" --nup /opt/peanuts-work/rhythm/
echo BUILD_EXIT=$?
