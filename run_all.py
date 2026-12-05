
import json
import subprocess
import os
import sys

import clean_icons
import convert
from generate import itemlist, itemgroups, missiongroups
import parse_icon_data
from filepaths import Paths

if __name__ == '__main__':
    with open('workspace.json', 'r') as fp:
        workspace = json.load(fp)
    if '-h' in sys.argv or '--help' in sys.argv:
        print("run_all.py [-h] [--full]")
        print("  --full: runs the full process by deleting old icons and re-converting them")
        sys.exit()
    FAST = '--full' not in sys.argv
    paths = Paths()
    paths.is_beta = True
    paths.icon_paths = 'data/beta_icon_paths.json'
    paths.icon_manifest = 'data/beta_icon_manifest.json'
    paths.item_data = 'data/beta_item_data.json'
    paths.item_groups = 'data/beta_item_groups.json'
    paths.mission_data = 'data/beta_mission_data.json'
    paths.mission_groups = 'data/beta_mission_groups.json'

    paths.items_html = 'betaitems.html'
    paths.item_groups_html = 'betaitemgroups.html'
    paths.mission_groups_html = 'betamissiongroups.html'

    current_dir = os.path.abspath(os.path.dirname(__file__))
    env = os.environ
    ap_dir = workspace['ap_files']
    env['PYTHONPATH'] = ap_dir + os.pathsep + current_dir
    python_binary = sys.executable
    if os.path.isdir(f'{ap_dir}/venv'):
        python_binary = f'{ap_dir}/venv/bin/python3'
        env['VIRTUAL_ENV'] = f'{ap_dir}/venv'
        env['PATH'] = f'{ap_dir}/venv/bin:{env["PATH"]}'
    if FAST:
        return_code = subprocess.call([python_binary, '-m', 'scripts.clean'], env=env, cwd=workspace['ap_files'])
        assert not return_code
    return_code = subprocess.call([python_binary, '-m', 'scripts.export_item_data', paths.item_data, paths.item_groups], env=env)
    assert not return_code
    return_code = subprocess.call([
        python_binary, '-m', 'scripts.export_mission_data', paths.mission_groups, paths.mission_data,
    ], env=env)
    assert not return_code
    if FAST:
        return_code = subprocess.call([python_binary, '-m', 'scripts.clean', '-r'], env=env, cwd=workspace['ap_files'])
        assert not return_code

    parse_icon_data.main(paths)
    if not FAST: clean_icons.main()
    convert.main(paths, fast=FAST)
    itemlist.main(paths)
    missiongroups.main(paths)
    itemgroups.main(paths)
