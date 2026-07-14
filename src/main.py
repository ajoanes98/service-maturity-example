"""Minimal rewards catalog stub for the service maturity workshop track."""


def health() -> dict:
    return {"status": "ok", "service": "rewards-catalog"}


if __name__ == "__main__":
    print(health())
