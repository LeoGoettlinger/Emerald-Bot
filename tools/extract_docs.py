#!/usr/bin/env python3
"""
tools/extract_docs.py - Extract ground truth from the bot headlessly.

This script loads the bot without connecting to Discord and extracts:
- All 46 guild modules (name, dashboard category, description)
- Full slash command tree (every command with name, description, options)
- Every owner DM "!" command with syntax + description
- Every module's config schema (per-guild keys + default values)
- Dashboard routes (method, path, auth level)

Output: docs/_ground_truth.json
"""

import asyncio
import importlib
import inspect
import json
import os
import sys
import textwrap
from pathlib import Path
from typing import Any, Dict, List, Optional, Set

# Add project root to path
PROJECT_ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

os.chdir(PROJECT_ROOT)

# Set minimal env for headless operation
os.environ.setdefault("TOKEN", "HEADLESS_DUMMY_TOKEN")
os.environ.setdefault("OWNER_ID", "123456789012345678")
os.environ.setdefault("CLIENT_ID", "123456789012345678")


def get_type_name(discord_type: Any) -> str:
    """Convert a discord.py option type to a readable string."""
    type_map = {
        1: "SUB_COMMAND",
        2: "SUB_COMMAND_GROUP",
        3: "STRING",
        4: "INTEGER",
        5: "BOOLEAN",
        6: "USER",
        7: "CHANNEL",
        8: "ROLE",
        9: "MENTIONABLE",
        10: "NUMBER",
        11: "ATTACHMENT",
    }
    if isinstance(discord_type, int):
        return type_map.get(discord_type, str(discord_type))
    name = str(discord_type)
    if ".'" in name:
        name = name.split("'.")[-1].rstrip("'>")
    return name


def extract_commands_from_source(module_path: str, module_name: str) -> Dict[str, List[Dict]]:
    """Extract commands by analyzing source code decorators."""
    slash_commands = []
    prefix_commands = []

    module_dir = Path(module_path)
    if not module_dir.exists():
        return {"slash": slash_commands, "prefix": prefix_commands}

    # Walk through all Python files in the module
    for py_file in module_dir.rglob("*.py"):
        if "__pycache__" in str(py_file):
            continue

        try:
            source = py_file.read_text(encoding="utf-8")
        except Exception:
            continue

        # Extract slash commands from @commands.hybrid_command, @app_commands.command, @slash_command
        import re

        # Find @commands.hybrid_command() decorators
        for match in re.finditer(r'@commands\.hybrid_command\((.*?)\)', source, re.DOTALL):
            cmd_info = {"name": "unknown", "description": "", "module": module_name, "options": [], "file": str(py_file)}
            args = match.group(1)

            # Extract name
            name_match = re.search(r'name\s*=\s*["\']([^"\']+)["\']', args)
            if name_match:
                cmd_info["name"] = name_match.group(1)

            # Extract description
            desc_match = re.search(r'description\s*=\s*["\']([^"\']+)["\']', args)
            if desc_match:
                cmd_info["description"] = desc_match.group(1)

            # Extract aliases
            aliases_match = re.search(r'aliases\s*=\s*\[([^\]]+)\]', args)
            if aliases_match:
                cmd_info["aliases"] = [a.strip().strip('"').strip("'") for a in aliases_match.group(1).split(",")]

            # Find the function definition after the decorator
            func_start = match.end()
            func_match = re.search(r'async\s+def\s+(\w+)\s*\(([^)]*)\)', source[func_start:])
            if func_match:
                func_name = func_match.group(1)
                if cmd_info["name"] == "unknown":
                    cmd_info["name"] = func_name
                params = func_match.group(2)
                # Extract parameters as options
                for param in params.split(","):
                    param = param.strip()
                    if param in ("self", "ctx", "interaction"):
                        continue
                    if ":" in param:
                        param_name = param.split(":")[0].strip()
                        param_type = param.split(":")[1].strip()
                        if "=" in param_type:
                            param_type, default = param_type.split("=", 1)
                            param_type = param_type.strip()
                            default = default.strip()
                        else:
                            default = None
                        cmd_info["options"].append({
                            "name": param_name,
                            "type": param_type,
                            "required": default is None,
                            "default": default,
                        })

            slash_commands.append(cmd_info)

        # Find @commands.command() decorators
        for match in re.finditer(r'@commands\.command\((.*?)\)', source, re.DOTALL):
            cmd_info = {"name": "unknown", "description": "", "module": module_name, "options": [], "file": str(py_file)}
            args = match.group(1)

            # Extract name
            name_match = re.search(r'name\s*=\s*["\']([^"\']+)["\']', args)
            if name_match:
                cmd_info["name"] = name_match.group(1)

            # Extract description
            desc_match = re.search(r'description\s*=\s*["\']([^"\']+)["\']', args)
            if desc_match:
                cmd_info["description"] = desc_match.group(1)

            # Extract aliases
            aliases_match = re.search(r'aliases\s*=\s*\[([^\]]+)\]', args)
            if aliases_match:
                cmd_info["aliases"] = [a.strip().strip('"').strip("'") for a in aliases_match.group(1).split(",")]

            # Find the function definition after the decorator
            func_start = match.end()
            func_match = re.search(r'async\s+def\s+(\w+)\s*\(([^)]*)\)', source[func_start:])
            if func_match:
                func_name = func_match.group(1)
                if cmd_info["name"] == "unknown":
                    cmd_info["name"] = func_name
                params = func_match.group(2)
                # Extract parameters as options
                for param in params.split(","):
                    param = param.strip()
                    if param in ("self", "ctx", "interaction") or not param:
                        continue
                    if ":" in param:
                        param_name = param.split(":")[0].strip()
                        param_type = param.split(":")[1].strip()
                        if "=" in param_type:
                            param_type, default = param_type.split("=", 1)
                            param_type = param_type.strip()
                            default = default.strip()
                        else:
                            default = None
                        cmd_info["options"].append({
                            "name": param_name,
                            "type": param_type,
                            "required": default is None,
                            "default": default,
                        })

            prefix_commands.append(cmd_info)

    return {"slash": slash_commands, "prefix": prefix_commands}


def extract_config_from_source(module_path: str, module_name: str) -> Dict[str, Any]:
    """Extract config schema by analyzing Config.get_conf calls."""
    config_schemas = {}

    module_dir = Path(module_path)
    if not module_dir.exists():
        return config_schemas

    import re

    for py_file in module_dir.rglob("*.py"):
        if "__pycache__" in str(py_file):
            continue

        try:
            source = py_file.read_text(encoding="utf-8")
        except Exception:
            continue

        # Find Config.get_conf calls
        for match in re.finditer(r'Config\.get_conf\(([^)]+)\)', source):
            args = match.group(1)
            # Extract identifier (usually first arg)
            id_match = re.search(r'(\d+)', args)
            if id_match:
                config_id = id_match.group(1)
                if module_name not in config_schemas:
                    config_schemas[module_name] = {"config_id": config_id, "per_guild_keys": []}

        # Find register_guild calls
        for match in re.finditer(r'register_guild\((.*?)\)', source, re.DOTALL):
            args = match.group(1)
            # Extract key=True/False pairs
            for key_match in re.finditer(r'(\w+)\s*=\s*(True|False|\d+|["\'][^"\']*["\'])', args):
                key = key_match.group(1)
                default = key_match.group(2)
                if module_name in config_schemas:
                    if key not in [k["key"] for k in config_schemas[module_name].get("per_guild_keys", [])]:
                        config_schemas[module_name].setdefault("per_guild_keys", []).append({
                            "key": key,
                            "default": default,
                        })

    return config_schemas


def extract_dashboard_routes() -> List[Dict[str, Any]]:
    """Extract dashboard routes from the Flask app."""
    routes = []

    try:
        from emerald.dashboard.app import app as dashboard_app

        for rule in dashboard_app.url_map.iter_rules():
            if rule.endpoint.startswith("static"):
                continue

            # Get the view function
            view_func = dashboard_app.view_functions.get(rule.endpoint)
            if not view_func:
                continue

            # Get docstring
            doc = view_func.__doc__ or ""
            description = doc.strip().split("\n")[0] if doc else ""

            # Determine auth level from source
            try:
                source = inspect.getsource(view_func)
            except Exception:
                source = ""

            auth_level = "public"
            if "GLOBAL_ADMIN_ID" in source or "owner_id" in source:
                auth_level = "owner"
            elif "guild_owner" in source or "administrator" in source.lower():
                auth_level = "guild_admin"
            elif "session" in source.lower() and "oauth" in source.lower():
                auth_level = "oauth"

            routes.append({
                "endpoint": rule.endpoint,
                "path": rule.rule,
                "methods": sorted(rule.methods - {"HEAD", "OPTIONS"}),
                "auth_level": auth_level,
                "description": description,
            })

    except Exception as e:
        print(f"Warning: Could not extract dashboard routes: {e}")

    return routes


async def extract_ground_truth() -> Dict[str, Any]:
    """Main extraction function."""
    ground_truth = {
        "modules": {},
        "slash_commands": [],
        "prefix_commands": [],
        "dashboard_routes": [],
        "config_schemas": {},
        "metadata": {
            "total_modules": 0,
            "total_slash_commands": 0,
            "total_prefix_commands": 0,
            "total_dashboard_routes": 0,
        }
    }

    # Import core modules
    from emerald.core._cog_manager import GUILD_MODULES
    from emerald.core.data_manager import load_basic_configuration

    # Load basic configuration
    try:
        load_basic_configuration("emerald")
    except Exception as e:
        print(f"Warning: Could not load basic config: {e}")

    # Get the module list
    module_names = sorted(GUILD_MODULES)
    ground_truth["metadata"]["total_modules"] = len(module_names)

    # Dashboard categories mapping
    dashboard_categories = {
        "admin": "Server-Verwaltung",
        "alias": "Server-Verwaltung",
        "aliases": "Server-Verwaltung",
        "analytics": "Analytik",
        "automation": "Automatisierung",
        "backup": "Sicherung",
        "calculator": "Werkzeuge",
        "cleanup": "Moderation",
        "communication": "Kommunikation",
        "customcom": "Server-Verwaltung",
        "customization": "Anpassung",
        "developer_tools": "Entwickler-Werkzeuge",
        "economy": "Wirtschaft",
        "entertainment": "Unterhaltung",
        "events": "Events",
        "filter": "Moderation",
        "fun": "Unterhaltung",
        "gaming": "Gaming",
        "general": "Werkzeuge",
        "image": "Medien",
        "information": "Informationen",
        "integrations": "Integrationen",
        "logging": "Protokollierung",
        "media": "Medien",
        "misc": "Werkzeuge",
        "mod": "Moderation",
        "moderation": "Moderation",
        "modlog": "Moderation",
        "mutes": "Moderation",
        "permissions": "Moderation",
        "reacttocommand": "Automatisierung",
        "reminders": "Werkzeuge",
        "reports": "Moderation",
        "role_management": "Rollen-Verwaltung",
        "security": "Sicherheit",
        "server_management": "Server-Verwaltung",
        "serverstats": "Analytik",
        "social": "Soziales",
        "streams": "Medien",
        "support": "Support",
        "tags": "Kommunikation",
        "translate": "Kommunikation",
        "trivia": "Unterhaltung",
        "uptime": "Analytik",
        "utility": "Werkzeuge",
        "warnings": "Moderation",
    }

    # Process each module
    for module_name in module_names:
        module_info = {
            "name": module_name,
            "dashboard_category": dashboard_categories.get(module_name, "Sonstiges"),
            "description": "",
            "cog_classes": [],
            "slash_commands": [],
            "prefix_commands": [],
        }

        # Try to import the module
        module_path = PROJECT_ROOT / "emerald" / "modules" / module_name
        try:
            module = importlib.import_module(f"emerald.modules.{module_name}")

            # Get module docstring
            if module.__doc__:
                module_info["description"] = module.__doc__.strip().split("\n")[0]

            # Find all Cog classes in the module
            for name, obj in inspect.getmembers(module, inspect.isclass):
                if name in ("Cog", "commands", "DashboardIntegration"):
                    continue
                if hasattr(obj, "__mro__"):
                    for base in obj.__mro__:
                        if base.__name__ == "Cog" and "discord" in str(base.__module__):
                            module_info["cog_classes"].append(name)
                            break

            # Also check submodules
            if module_path.exists():
                for importer, modname, ispkg in __import__("pkgutil").walk_packages(
                    [str(module_path)], prefix=f"emerald.modules.{module_name}."
                ):
                    try:
                        submodule = importlib.import_module(modname)
                        for name, obj in inspect.getmembers(submodule, inspect.isclass):
                            if name in ("Cog", "commands", "DashboardIntegration"):
                                continue
                            if hasattr(obj, "__mro__"):
                                for base in obj.__mro__:
                                    if base.__name__ == "Cog" and "discord" in str(base.__module__):
                                        if name not in module_info["cog_classes"]:
                                            module_info["cog_classes"].append(name)
                                        break
                    except Exception:
                        pass

        except ImportError as e:
            module_info["description"] = f"Module not importable: {e}"
        except Exception as e:
            module_info["description"] = f"Error: {e}"

        # Extract commands from source
        if module_path.exists():
            commands = extract_commands_from_source(str(module_path), module_name)
            module_info["slash_commands"] = commands["slash"]
            module_info["prefix_commands"] = commands["prefix"]

            # Add to global lists
            ground_truth["slash_commands"].extend(commands["slash"])
            ground_truth["prefix_commands"].extend(commands["prefix"])

        ground_truth["modules"][module_name] = module_info

    # Extract config schemas
    for module_name in module_names:
        module_path = PROJECT_ROOT / "emerald" / "modules" / module_name
        if module_path.exists():
            schemas = extract_config_from_source(str(module_path), module_name)
            ground_truth["config_schemas"].update(schemas)

    # Extract dashboard routes
    ground_truth["dashboard_routes"] = extract_dashboard_routes()

    # Update metadata
    ground_truth["metadata"]["total_slash_commands"] = len(ground_truth["slash_commands"])
    ground_truth["metadata"]["total_prefix_commands"] = len(ground_truth["prefix_commands"])
    ground_truth["metadata"]["total_dashboard_routes"] = len(ground_truth["dashboard_routes"])

    return ground_truth


async def main():
    """Run the extraction and save to JSON."""
    print("Extracting ground truth from bot...")
    print("=" * 60)

    ground_truth = await extract_ground_truth()

    # Save to JSON
    output_path = PROJECT_ROOT / "docs" / "_ground_truth.json"
    output_path.parent.mkdir(exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(ground_truth, f, indent=2, ensure_ascii=False, default=str)

    print(f"\nGround truth saved to: {output_path}")
    print(f"Modules: {ground_truth['metadata']['total_modules']}")
    print(f"Slash commands: {ground_truth['metadata']['total_slash_commands']}")
    print(f"Prefix commands: {ground_truth['metadata']['total_prefix_commands']}")
    print(f"Dashboard routes: {ground_truth['metadata']['total_dashboard_routes']}")


if __name__ == "__main__":
    asyncio.run(main())
