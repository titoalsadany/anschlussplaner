"""Projects and settings from before the rename to Anschlussplaner keep working."""
import importlib, json, os, subprocess, sys

from anschlussplaner.projects import ProjectFile  # noqa: F401  (import path must exist)


def test_old_project_file_format_is_accepted():
    from anschlussplaner import projects
    field = projects.ProjectFile.model_fields['format']
    assert 'gridform-project' in str(field.annotation) and 'anschlussplaner-project' in str(field.annotation)


def test_old_setting_names_still_apply():
    code = "import os, anschlussplaner; print(os.environ.get('ANSCHLUSSPLANER_DB'))"
    env = {**os.environ, 'GRIDFORM_DB': '/tmp/legacy.sqlite3'}
    env.pop('ANSCHLUSSPLANER_DB', None)
    out = subprocess.run([sys.executable, '-c', code], env=env, capture_output=True, text=True, check=True).stdout.strip()
    assert out == '/tmp/legacy.sqlite3'
