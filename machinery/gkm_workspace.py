"""Resume one arm's prior snapshot or start a round from its checked library."""
from pathlib import Path

from .study_common import (Invalid, canonical, digest, inside, inventory, read,
                           retention_room, sha, verify_snapshot, write)
from .study_discoveries import verify as verify_discovery


def _protected(arm, files):
    seal = read(arm.study/'seal.json')
    if digest(seal) != arm.s['seal_hash']:
        raise Invalid('workspace seal changed')
    protected = dict(seal['seed'])
    research = arm.s['research']
    for group in ('knowledge', 'components'):
        for record in research[group].values():
            for name, expected in record['source_files'].items():
                if protected.setdefault(name, expected) != expected:
                    raise Invalid('conflicting protected source versions')
    for name, expected in protected.items():
        path = inside(arm.workspace, name)
        if not path.is_file() or sha(path) != expected:
            raise Invalid('protected workspace source changed: '+name)
        if Path(name).parts[0] in ('MathGKM', 'research', 'evidence') and files.get(name) != expected:
            raise Invalid('protected source missing from parent snapshot: '+name)

    # Branch candidates stay in their immutable inbox. A pending candidate
    # must never promote an identically named main-workspace draft.
    for key in research.get('pending_discoveries', {}):
        verify_discovery(arm, research, arm.workspace, key)
    return {name: value for name, value in files.items() if name in protected}


def _isolate_caches(workspace, transaction):
    # Move without copying or deleting any data. The pinned .lake/packages
    # tree remains in place. Re-entry after either rename is harmless.
    if (workspace/'.lake').is_symlink():
        raise Invalid('aliased Lake directory')
    for name, destination in (('.scratch', 'prior-scratch'), ('.lake/build', 'prior-build')):
        current, saved = workspace/name, transaction/destination
        for path in (current, saved):
            if path.is_symlink() or (path.exists() and not path.is_dir()):
                raise Invalid('invalid workspace cache directory')
        if current.exists() and any(current.iterdir()):
            if saved.exists():
                raise Invalid('workspace cache changed during reset')
            current.rename(saved)
    (workspace/'.scratch').mkdir(exist_ok=True)


def prepare_workspace(arm, transaction, reset: bool):
    """Run under the study lock before start.json, including on crash recovery.

    The prior snapshot fixes the entire allowed input. Once an intent exists
    the only permitted differences are already archived drafts removed by
    this reset. No path read from the intent controls a filesystem operation.
    """
    if (transaction/'start.json').exists() or type(reset) is not bool:
        raise Invalid('workspace preparation requires an unstarted round and explicit reset flag')
    workspace, index = arm.workspace, arm.s['round']
    if any((workspace/path).is_symlink() for path in ('history', 'history/objects', 'history/manifests')):
        raise Invalid('aliased workspace history')
    parent = arm.root/'snapshots'/('initial' if not index else f'round-{index-1:04d}')
    snapshot = verify_snapshot(parent)
    before = snapshot['files']
    protected = _protected(arm, before)
    after = protected if reset else before
    intent = {'round': index, 'reset': reset, 'parent': snapshot['binding'],
              'seal': arm.s['seal_hash'], 'retained': digest(after),
              'pending': digest(arm.s['research'].get('pending_discoveries', {}))}
    journal = transaction/'workspace-preparation.json'
    current = inventory(workspace)
    # archive_sources replaces its round manifest at round close. Keep a
    # permanent pre-reset index so the researcher can recover each draft by
    # name from history/objects even after later rounds reuse that name.
    manifest = inside(workspace, f'history/manifests/wip-{index:04d}.json')
    if journal.exists():
        if read(journal) != intent:
            raise Invalid('workspace preparation intent changed')
        if not after.items() <= current.items() <= before.items():
            raise Invalid('workspace changed during preparation')
    else:
        if current != before:
            raise Invalid('workspace differs from frozen parent')
        arm.archive_sources()
        extra = len(canonical(intent).encode()) + 1
        if reset and not manifest.exists():
            extra += len(canonical(before).encode()) + 1
        retention_room(arm.root, extra)
        if reset and not manifest.exists():
            write(manifest, before)
        write(journal, intent)

    if reset:
        if not manifest.is_file() or read(manifest) != before:
            raise Invalid('pre-reset history manifest changed')
        for hashed in set(before.values()):
            archived = inside(workspace, 'history/objects/'+hashed)
            if not archived.is_file() or sha(archived) != hashed:
                raise Invalid('pre-reset history object changed')
        _isolate_caches(workspace, transaction)
        for name in sorted(current.keys() - after.keys()):
            path = inside(workspace, name)
            if not path.is_file() or sha(path) != before[name]:
                raise Invalid('draft changed during reset: '+name)
            path.unlink()
        if inventory(workspace) != after:
            raise Invalid('reset failed to reproduce the retained workspace')
