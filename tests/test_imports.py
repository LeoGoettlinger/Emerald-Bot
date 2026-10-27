"""Tests for Emerald Bot package imports and basic structure."""

import importlib
import sys
import os

# Ensure the project root is on sys.path for imports
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)


def test_emerald_package_imports():
    """Test that the emerald package can be imported."""
    emerald = importlib.import_module("emerald")
    assert emerald is not None
    assert hasattr(emerald, "__version__")
    assert hasattr(emerald, "__main__")


def test_emerald_main_module_imports():
    """Test that emerald.__main__ can be imported."""
    main_mod = importlib.import_module("emerald.__main__")
    assert main_mod is not None
    assert hasattr(main_mod, "main")


def test_core_i18n_default_locale():
    """Test that the default locale is de-DE."""
    from emerald.core import _i18n
    assert _i18n.FRESH_INSTALL_LOCALE == "de-DE"
    assert _i18n.current_locale_default == "de-DE"


def test_core_config_imports():
    """Test that core config imports correctly."""
    from emerald.core.config import Config
    assert Config is not None


def test_locale_files_exist():
    """Test that de-DE locale file exists in core locales."""
    locale_path = os.path.join(PROJECT_ROOT, "emerald", "core", "locales", "de-DE.po")
    assert os.path.exists(locale_path), "de-DE.po locale file missing"


def test_new_modules_exist():
    """Test that all new feature modules exist."""
    new_modules = [
        "leveling",
        "giveaways",
        "welcome",
        "starboard",
        "tempvoice",
        "suggestions",
        "polls",
        "afk",
        "birthdays",
    ]
    for module_name in new_modules:
        module_path = os.path.join(PROJECT_ROOT, "emerald", "modules", module_name)
        assert os.path.isdir(module_path), f"Module directory missing: {module_name}"
        assert os.path.exists(os.path.join(module_path, "__init__.py")), f"__init__.py missing for {module_name}"
        assert os.path.exists(os.path.join(module_path, "info.json")), f"info.json missing for {module_name}"


def test_cog_manager_has_modules():
    """Test that new modules are registered in GUILD_MODULES."""
    from emerald.core._cog_manager import GUILD_MODULES
    expected_modules = [
        "leveling",
        "giveaways",
        "welcome",
        "starboard",
        "tempvoice",
        "suggestions",
        "polls",
        "afk",
        "birthdays",
    ]
    for module_name in expected_modules:
        assert module_name in GUILD_MODULES, f"Module {module_name} not in GUILD_MODULES"


def test_dashboard_has_socketio():
    """Test that the dashboard app includes SocketIO support."""
    from emerald.dashboard.app import app
    assert hasattr(app, "extensions"), "Flask app should have extensions (SocketIO)"
    assert "socketio" in app.extensions, "SocketIO should be initialized on the app"
