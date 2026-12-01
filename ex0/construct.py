import os
import sys
import site


def main() -> None:
    if sys.prefix == sys.base_prefix:
        print("LABORATORY STATUS: You are working in the open")
        print(f"Current Python: {sys.executable}")
        print("Virtual Environment: None detected")
        print()
        print("WARNING: You are in the global environment!")
        print("Every reagent you install here leaks into the whole system.")
        print()
        print("To seal the laboratory, run:")
        print("python3 -m venv lab_env")
        print("source lab_env/bin/activate  # On Unix")
        print("lab_env\\Scripts\\activate  # On Windows")
        print()
        print("Then run this program again.")
        print()
        print("Global reagent installation paths:")
        for path in site.getsitepackages():
            print(path)
    else:
        env_name = os.path.basename(sys.prefix)

        print("LABORATORY STATUS: The laboratory is sealed")
        print(f"Current Python: {sys.executable}")
        print(f"Virtual Environment: {env_name}")
        print(f"Environment Path: {sys.prefix}")
        print()
        print("SUCCESS: You are working in an isolated environment!")
        print("Safe to install reagents without affecting")
        print("the global system.")
        print()
        print("Reagent installation path:")
        for path in site.getsitepackages([sys.prefix]):
            print(path)
        print()
        print("Global reagent installation paths:")
        for path in site.getsitepackages([sys.base_prefix]):
            print(path)


if __name__ == "__main__":
    main()
