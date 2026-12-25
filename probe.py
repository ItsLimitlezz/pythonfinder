import os
import time

from pythonfinder.utils import version_utils
from pythonfinder.utils.path_utils import _read_reparse_point, is_store_placeholder

apps = os.path.join(os.environ["LOCALAPPDATA"], "Microsoft", "WindowsApps")
for name in ("python.exe", "python3.exe", "winget.exe", "wt.exe", r"Microsoft.DesktopAppInstaller_8wekyb3d8bbwe\\python.exe"):
    path = os.path.join(apps, name)
    print(name, is_store_placeholder(path), _read_reparse_point(path).decode("utf-16-le", "replace")[4:].split("\0"))


def ask(path):
    t = time.time()
    try:
        r = version_utils.get_python_version(path)
    except Exception as e:
        r = repr(e)
    return "%.3f s %s" % (time.time() - t, r)


path = os.path.join(apps, "python3.exe")
print("new:", ask(path))
version_utils.is_store_placeholder = lambda path: False
print("old:", ask(path))
