#!/bin/sh
wget "https://raw.githubusercontent.com/larsmans/wordnet-domains-sentiwords/refs/heads/master/wn-domains/wn-domains-3.2-20070223"
python3 -m pip install -r $PWD/requirements.txt
python3 $PWD/build.py
mkdir -p build
cd build
cmake -DCMAKE_INSTALL_PREFIX=../install ..
cmake --build $PWD --target install 2>&1 | tee $PWD/build.log
cd ..

