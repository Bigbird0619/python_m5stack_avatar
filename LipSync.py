# Converted from LipSync.h (C++) to Python.
# This module provides a lip_sync loop function that updates an Avatar's mouth
# open ratio based on a TTS engine audio level.

import time
from typing import Any, Optional

def lip_sync(ctx: Any,
             tts: Optional[Any] = None,
             sample_interval: float = 0.033) -> None:
    """
    Continuously poll a TTS engine level and update the Avatar mouth open ratio.

    Args:
      ctx: DriveContext-like object or Avatar instance.
           - If ctx has getAvatar(), it will be used (mimics C++ DriveContext).
           - Otherwise ctx itself is assumed to be the Avatar instance.
      tts: Optional TTS engine object. If not provided, this function will try
           to use (in priority order):
             - a global variable named `TTS` (to match the original code)
             - avatar.tts attribute if present
           The TTS object is expected to provide either getLevel() or get_level()
           that returns a non-negative numeric audio level.
      sample_interval: seconds between polls (default ~= 33 ms).

    Behavior:
      - level is read from the TTS object, normalized by dividing by 12000.0
      - mouth open ratio is set to min(1.0, level/12000.0) via
        avatar.setMouthOpenRatio(value)
      - loop runs until avatar exposes a stop event (avatar._stop_event) and it
        is set, or until KeyboardInterrupt occurs.
    """
    # Resolve avatar, allowing either ctx.getAvatar() or ctx as Avatar.
    if hasattr(ctx, "getAvatar") and callable(getattr(ctx, "getAvatar")):
        avatar = ctx.getAvatar()
    else:
        avatar = ctx

    # Resolve TTS object if not passed
    resolved_tts = tts
    if resolved_tts is None:
        resolved_tts = globals().get("TTS", None)
    if resolved_tts is None and hasattr(avatar, "tts"):
        resolved_tts = getattr(avatar, "tts")

    # Helper to read level with flexible method name
    def _read_level(tts_obj):
        if tts_obj is None:
            return 0.0
        if hasattr(tts_obj, "getLevel") and callable(getattr(tts_obj, "getLevel")):
            try:
                return float(tts_obj.getLevel())
            except Exception:
                return 0.0
        if hasattr(tts_obj, "get_level") and callable(getattr(tts_obj, "get_level")):
            try:
                return float(tts_obj.get_level())
            except Exception:
                return 0.0
        # fallback: try attribute 'level'
        lvl = getattr(tts_obj, "level", 0.0)
        try:
            return float(lvl)
        except Exception:
            return 0.0

    # Determine a stop condition: prefer avatar._stop_event (threading.Event).
    stop_event = getattr(avatar, "_stop_event", None)

    try:
        # Loop until stop_event is set (if provided). If no stop_event, loop forever.
        while True:
            if stop_event is not None:
                try:
                    if stop_event.is_set():
                        break
                except Exception:
                    # If stop_event exists but doesn't support is_set(), ignore it.
                    pass

            level = _read_level(resolved_tts)
            # Normalization constant kept the same as original C++ implementation.
            f = level / 12000.0 if level >= 0 else 0.0
            open_ratio = min(1.0, f)
            # Safety: ensure avatar has setMouthOpenRatio
            if hasattr(avatar, "setMouthOpenRatio") and callable(getattr(avatar, "setMouthOpenRatio")):
                try:
                    avatar.setMouthOpenRatio(open_ratio)
                except Exception:
                    # swallow exceptions to keep loop running
                    pass
            # sleep for the sample interval
            time.sleep(sample_interval)
    except KeyboardInterrupt:
        # Allow graceful termination via Ctrl+C in interactive runs.
        return