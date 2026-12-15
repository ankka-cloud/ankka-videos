#!/usr/bin/env python3
"""The recording frame: origin and logical size of the recording display.

The recording display is the one in the 1280 x 720 HiDPI mode (2560 x 1440 pixels, every app at 2x),
which is the Dell U2520D set that way in System Settings > Displays for a sitting. Falls back to the
main display. Prints `x y width height` in the global logical coordinates AppleScript's System Events
uses (origin top left of the main display).
"""
import ctypes, ctypes.util, sys

cg = ctypes.CDLL(ctypes.util.find_library("CoreGraphics"))

class CGPoint(ctypes.Structure): _fields_ = [("x", ctypes.c_double), ("y", ctypes.c_double)]
class CGSize(ctypes.Structure): _fields_ = [("width", ctypes.c_double), ("height", ctypes.c_double)]
class CGRect(ctypes.Structure): _fields_ = [("origin", CGPoint), ("size", CGSize)]

cg.CGDisplayBounds.restype = CGRect
cg.CGDisplayBounds.argtypes = [ctypes.c_uint32]
cg.CGDisplayPixelsWide.restype = ctypes.c_size_t
cg.CGDisplayPixelsWide.argtypes = [ctypes.c_uint32]
cg.CGMainDisplayID.restype = ctypes.c_uint32

ids = (ctypes.c_uint32 * 16)()
count = ctypes.c_uint32(0)
cg.CGGetOnlineDisplayList(16, ids, ctypes.byref(count))
want_w, want_h = int(sys.argv[1]) if len(sys.argv) > 2 else 1280, int(sys.argv[2]) if len(sys.argv) > 2 else 720

chosen = None
for i in range(count.value):
    b = cg.CGDisplayBounds(ids[i])
    if int(b.size.width) == want_w and int(b.size.height) == want_h:
        chosen = b
        break
if chosen is None:
    chosen = cg.CGDisplayBounds(cg.CGMainDisplayID())
    print(f"no display is {want_w} x {want_h} logical; using the main display", file=sys.stderr)
print(int(chosen.origin.x), int(chosen.origin.y), int(chosen.size.width), int(chosen.size.height))
