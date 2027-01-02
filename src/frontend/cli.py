# SPDX-License-Identifier: BSD-3-Clause
"""Two standalone command-line entry points, sharing backend and GUI."""
from __future__ import annotations
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import sys
from . import backend as b
from .i18n import tr


def main(kind, argv=None):
    args_list = list(sys.argv[1:] if argv is None else argv)
    parser = argparse.ArgumentParser(
        description=tr("AS3K ROM builder") if kind == "builder" else tr("AS3K temporary SmartApplet test"))
    parser.add_argument("--gui", action="store_true", help=tr("open the window"))
    parser.add_argument("--base", type=Path, help=tr("System 3 Flash image, 1 MiB, read only"))
    parser.add_argument("--applet", type=Path, action="append", default=[], help=tr("compiled .OS3KApp file"))
    parser.add_argument("--report", type=Path, help=tr("new JSON report of the operation"))
    parser.add_argument("--machine", choices=["asma3ksb","asma3ksw"], default="asma3ksw")
    parser.add_argument("--rompath", help=tr("folders with the ROM sets"))
    parser.add_argument("--headless", action="store_true")
    parser.add_argument("--seconds", type=int, help=tr("limit of emulated time"))
    parser.add_argument("--observer", type=Path, help=tr("Lua script to run"))
    if kind == "builder":
        parser.add_argument("--output", type=Path, help=tr("new ROM; never overwrites a file"))
        parser.add_argument("--project", type=Path, help=tr("load a saved selection"))
        parser.add_argument("--save-project", type=Path, help=tr("save the selection"))
        parser.add_argument("--retain-base", action="store_true", help=tr("keep the applets of the base ROM first"))
        parser.add_argument("--inspect", action="store_true", help=tr("check the ROM and list its applets"))
        parser.add_argument("--open", action="store_true", help=tr("open the new ROM in the emulator"))
    else:
        parser.add_argument("--session-parent", type=Path, help=tr("parent folder of the temporary session"))
    args = parser.parse_args(args_list)
    try:
        if not args_list or args.gui:
            from .gui import show_tool
            return show_tool(kind, args)
        if kind == "builder":
            if args.report and args.report.exists():
                raise FileExistsError(args.report)
            base_path, base, apps = b.selection(args.base,args.applet,args.project,args.retain_base)
            if args.inspect and not args.applet and not args.project:
                apps = list(base.applets)
            if args.save_project:
                b.save_project(args.save_project,base_path,apps)
            if args.output:
                manifest = b.build(base,apps,args.output)
            elif args.inspect or args.save_project:
                _, manifest = base.compose(apps)
            else:
                raise b.FormatError(tr("Give --output, --inspect or --save-project; with no options the window opens"))
            result = dict(time_utc=datetime.now(timezone.utc).isoformat(), operation="rom-builder",
                          base=str(base_path), options=vars(args).copy(), manifest=manifest)
            result["options"] = {k:str(v) if isinstance(v,Path) else
                                  [str(x) for x in v] if isinstance(v,list) else v
                                  for k,v in result["options"].items()}
            if args.report:
                b.create_file(args.report,b.json_bytes(result))
            print(json.dumps(manifest,indent=2,ensure_ascii=False))
            if args.open:
                if not args.output:
                    raise b.FormatError(tr("--open needs --output"))
                return b.persistent_run(args.output,machine=args.machine,rompath=args.rompath,
                                        headless=args.headless,observer=args.observer,seconds=args.seconds)
            return 0
        if not args.base or len(args.applet) != 1:
            raise b.FormatError(tr("The temporary test needs --base and exactly one --applet"))
        base, app = b.Base.read(args.base), b.Applet.read(args.applet[0])
        result = b.temporary_test(base,app,machine=args.machine,rompath=args.rompath,
                    headless=args.headless,observer=args.observer,seconds=args.seconds,
                    report=args.report,session_parent=args.session_parent)
        result.pop("emulator_log",None)
        print(json.dumps(result,indent=2,ensure_ascii=False))
        return 0 if result["emulator_exit"] == 0 and result["cleaned"] else 1
    except KeyboardInterrupt:
        print(tr("Session interrupted; process and temporary files closed."),file=sys.stderr)
        return 130
    except (OSError,ValueError,KeyError,IndexError) as exc:
        print(f"ERROR: {exc}",file=sys.stderr)
        return 2
