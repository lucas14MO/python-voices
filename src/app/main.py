import sys

from core.run import run_engine 

def main():

    # CL args
    args = sys.argv

    # STDIN
    if not sys.stdin.isatty():
        args = [args[0]] + [sys.stdin.read().strip()] + args[1:]

    if len(args) < 2:
        print("pys esperaba algun comando. Revisar 'pyv help', 'pyv -h', o 'pyv --help'")
    
        sys.exit(1)

    sys.exit(run_engine(args))

if __name__ == "__main__":
    main()