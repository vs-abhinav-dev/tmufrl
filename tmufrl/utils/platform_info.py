import sys
import os

IS_LINUX = sys.platform.startswith("linux")
IS_WINDOWS = sys.platform.startswith("win")
IS_MAC = sys.platform == "darwin"

# Optional: session info
IS_WAYLAND = (
    IS_LINUX and
    os.environ.get("XDG_SESSION_TYPE") == "wayland"
)

IS_X11 = IS_LINUX and not IS_WAYLAND
