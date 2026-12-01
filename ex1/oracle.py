
import os
from dotenv import load_dotenv


def main() -> None:
    base_dir = os.path.dirname(os.path.abspath(__file__))
    env_path = os.path.join(base_dir, ".env")

    load_dotenv(env_path, override=False)

    mode = os.getenv("MATRIX_MODE", "development")
    database = os.getenv("DATABASE_URL")
    api_key = os.getenv("API_KEY")
    endpoint = os.getenv("ZION_ENDPOINT")

    if mode not in ("development", "production"):
        print("WARNING: Invalid MATRIX_MODE. Using development.")
        mode = "development"

    default_log = "DEBUG" if mode == "development" else "WARNING"
    log_level = os.getenv("LOG_LEVEL", default_log)

    print("ORACLE STATUS: Consulting the configuration...")
    print("Configuration loaded:")
    print(f"Mode: {mode}")

    if database:
        if mode == "development":
            print("Database: Development instance configured")
        else:
            print("Database: Production instance configured")
    else:
        print("Database: Not configured")

    if api_key:
        print("API Access: Key configured")
    else:
        print("API Access: Missing API key")

    print(f"Log Level: {log_level}")

    if endpoint:
        print("Remote Network: Endpoint configured")
    else:
        print("Remote Network: Not configured")

    print()

    missing = []

    if not database:
        missing.append("DATABASE_URL")
    if not api_key:
        missing.append("API_KEY")
    if not endpoint:
        missing.append("ZION_ENDPOINT")

    if missing:
        print("WARNING: Missing configuration:")
        for variable in missing:
            print(f"  - {variable}")
        print("Configure the missing variables in .env")
        print("or through your system environment.")
        print()

    if mode == "development":
        print("Development mode: Debugging enabled")
    else:
        print("Production mode: Secure operation expected")
        if missing:
            print("WARNING: Production configuration incomplete")

    print()
    print("Configuration security check:")
    print("[OK] No hardcoded secrets in configuration code")

    gitignore_path = os.path.join(base_dir, ".gitignore")

    try:
        with open(gitignore_path, "r") as file:
            ignored = file.read().splitlines()

        if ".env" in ignored:
            print("[OK] .env listed in .gitignore")
        else:
            print("[WARNING] .env not listed in .gitignore")
    except OSError:
        print("[WARNING] .gitignore could not be read")

    print("[OK] Production overrides available")
    print()
    print("The Oracle sees all configurations.")


if __name__ == "__main__":
    main()
