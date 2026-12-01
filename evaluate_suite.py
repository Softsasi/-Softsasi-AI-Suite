"""Health & routing check for the Softsasi Enterprise AI Suite Gateway."""

from gateway import SUITE_MODELS

if __name__ == "__main__":
    print("Configured Softsasi Suite Models:")
    for k, v in SUITE_MODELS.items():
        print(f"  - /v1/{k} -> {v['model']}")
