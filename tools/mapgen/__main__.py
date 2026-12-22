import sys

from .zonefile import lone_zero


def main(argv):
    """The surveyor's commands, called by the hundred, go straight to their module: cli imports every stage."""
    if argv[:1] in (['extract'], ['trim'], ['view']):
        from .bundle import write_readme
        write_readme()
        if argv[0] == 'view':
            from .view import main as run
        elif argv[0] == 'trim':
            from .extract_tools import trim_main as run
        else:
            from .extract import main as run
        return run(argv[1:])
    from .cli import main as run
    return run(argv)


sys.exit(main(lone_zero(sys.argv[1:])))
