#! /usr/bin/env bash
set -e
source ./.venv/bin/activate

# setting up tmLoader path
export TMLOADER_PATH="$HOME/.wine/drive_c/users/MrShah_21/AppData/Local/TMLoader/TMLoader.exe"

# setting up TmProfile
export TMLOADER_PROFILE_NAME="anyaforger"

# running main.py
python main.py
