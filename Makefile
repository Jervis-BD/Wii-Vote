.PHONY: help build test run clean

help:
	@echo "Voting system commands:"
	@echo "  make build  Build the Docker images"
	@echo "  make test   Run tests (not connected yet)"
	@echo "  make run    Start the application"
	@echo "  make clean  Stop and remove the containers"

build:
	docker compose build

test:
	@echo "Tests are not connected yet"
	@exit 1

run:
	docker compose up

clean:
	docker compose down
