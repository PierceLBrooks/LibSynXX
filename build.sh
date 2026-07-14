#!/bin/sh
python3 -m pip install -r $PWD/requirements.txt
python3 $PWD/build.py
mkdir -p build
cd build
cmake -DCMAKE_INSTALL_PREFIX=../install ..
cmake --build $PWD --target install
cd ..

