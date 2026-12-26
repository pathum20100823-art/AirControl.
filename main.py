"""AirControl PC Application Entrypoint."""

from __future__ import annotations

import argparse
import asyncio
import os
import shutil
import subprocess
import sys
import webbrowser
from pathlib import Path

from aiohttp import web

from aircontrol.adb_usb import setup_usb_reverse
from aircontrol.config import AirControlConfig
from aircontrol.discovery import LanDiscoveryResponder, get_local_ips
from aircontrol.gesture_engine import GestureEngine
from aircontrol.hud import FloatingHUD
from aircontrol.server import AirControlServer
from aircontrol.tray import TrayManager
from aircontrol.win32_input import Win32Controller


def open_dashboard_window(url: str) -> None:
    """Open the Dashboard as a clean native-style app window (Edge/Chrome --app mode)."""
    browser_candidates = [
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        shutil.which("msedge"),
        shutil.which("chrome"),
    ]
    for exe in browser_candidates:
        if exe and Path(exe).is_file():
            try:
                subprocess.Popen(
                    [exe, f"--app={url}", "--window-size=1220,800"],
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                )
                return
            except Exception:
                pass
    webbrowser.open(url)


async def run_server(no_browser: bool = False, no_hud: bool = False, no_tray: bool = False, port_override: int | None = None) -> None:
    config = AirControlConfig.load()
    if port_override:
        config.port = port_override

    controller = Win32Controller(dry_run=False)
    engine = GestureEngine(config=config, controller=controller)

    hud = None if no_hud else FloatingHUD(visible=config.show_hud)
    if hud:
        hud.start()

    server = AirControlServer(config=config, controller=controller, engine=engine, hud=hud)
    discovery = LanDiscoveryResponder(
        discovery_port=config.discovery_port,
        ws_port=config.port,
        pin_required_fn=lambda: config.require_pin,
    )
    discovery.start()

    runner = web.AppRunner(server.app)
    await runner.setup()
    site = web.TCPSite(runner, host="0.0.0.0", port=config.port)
    await site.start()

    ips = get_local_ips()
    dash_url = f"http://127.0.0.1:{config.port}/dashboard"
    if sys.stdout is not None:
        print("=" * 62)
        print("  AirControl PC - Hand Gesture Controller is RUNNING")
        print("=" * 62)
        print(f"  Dashboard : {dash_url}")
        print(f"  LAN IP    : {ips[0]}:{config.port}")
        print(f"  WebSocket : ws://{ips[0]}:{config.port}/ws")
        print(f"  PIN       : {config.pin} ({'Required' if config.require_pin else 'Optional'})")
        print("=" * 62)

    stop_event = asyncio.Event()
    loop = asyncio.get_running_loop()

    def _toggle_pause() -> bool:
        config.enabled = not config.enabled
        if not config.enabled:
            engine.reset()
        config.save()
        if hud:
            hud.update_state(config.mode, "Paused" if not config.enabled else "Active", bool(server.phone_clients), not config.enabled)
        return config.enabled

    def _cycle_mode() -> str:
        m = engine.cycle_mode()
        config.save()
        if hud:
            hud.update_state(m, f"Mode: {m}", bool(server.phone_clients), not config.enabled)
        return m

    def _toggle_hud() -> bool:
        config.show_hud = not config.show_hud
        config.save()
        if hud:
            hud.set_visible(config.show_hud)
        return config.show_hud

    def _usb_connect() -> None:
        setup_usb_reverse(config.port)

    def _quit() -> None:
        loop.call_soon_threadsafe(stop_event.set)

    tray = None
    if not no_tray:
        tray = TrayManager(
            on_open_dashboard=lambda: open_dashboard_window(dash_url),
            on_toggle_pause=_toggle_pause,
            on_cycle_mode=_cycle_mode,
            on_toggle_hud=_toggle_hud,
            on_usb_connect=_usb_connect,
            on_quit=_quit,
        )
        tray.start()

    if not no_browser:
        open_dashboard_window(dash_url)

    try:
        await stop_event.wait()
    except (KeyboardInterrupt, asyncio.CancelledError):
        pass
    finally:
        engine.reset()
        discovery.stop()
        if tray:
            tray.stop()
        if hud:
            hud.stop()
        await runner.cleanup()


def main() -> None:
    parser = argparse.ArgumentParser(description="AirControl PC Hand Gesture Server")
    parser.add_argument("--no-browser", action="store_true", help="Do not launch dashboard window automatically")
    parser.add_argument("--no-hud", action="store_true", help="Disable floating always-on-top HUD")
    parser.add_argument("--no-tray", action="store_true", help="Disable system tray icon")
    parser.add_argument("--port", type=int, default=None, help="Override listen port (default 8765)")
    args = parser.parse_args()

    try:
        asyncio.run(
            run_server(
                no_browser=args.no_browser,
                no_hud=args.no_hud,
                no_tray=args.no_tray,
                port_override=args.port,
            )
        )
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
