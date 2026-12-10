
.PHONY: dev stop restart status logs logs-api logs-web logs-db help

dev:
	bash ./dev.sh start

stop:
	bash ./dev.sh stop

restart:
	bash ./dev.sh restart

status:
	bash ./dev.sh status

logs:
	bash ./dev.sh logs

logs-api:
	bash ./dev.sh logs-api

logs-web:
	bash ./dev.sh logs-web

logs-db:
	bash ./dev.sh logs-db

help:
	bash ./dev.sh help
