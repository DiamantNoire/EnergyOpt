import uvicorn


def run() -> None:
    uvicorn.run(
        "energyopt.api:app",
        host="127.0.0.1",
        port=8000,
        log_level="info",
        reload=False,
    )


if __name__ == "__main__":
    run()
