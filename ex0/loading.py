import importlib


def main() -> None:
    reagents = {
        "pandas": "Data manipulation ready",
        "numpy": "Numerical computation ready",
    }

    missing = []

    print("REAGENT STATUS: Loading reagents...")
    print("Checking dependencies:")
    print()

    for name, description in reagents.items():
        try:
            module = importlib.import_module(name)
            print(f"[OK] {name} ({module.__version__}) - {description}")
        except ImportError:
            print(f"[MISSING] {name} - Not available")
            missing.append(name)

    print()
    print("pip vs Poetry:")
    print("requirements.txt declares what to install;")
    print("pip resolves dependencies at install time.")
    print("pyproject.toml declares the same constraints,")
    print("and Poetry records resolved versions in poetry.lock.")
    print()

    if missing:
        print(f"Missing reagents: {', '.join(missing)}")
        print("Install the reagents using one of these methods:")
        print()
        print("Using pip:")
        print("python3 -m pip install -r ex0/requirements.txt")
        print()
        print("Using Poetry:")
        print("cd ex0")
        print("poetry install")
        print("poetry run python loading.py")
    else:
        print("All reagents present and accounted for.")


if __name__ == "__main__":
    main()
