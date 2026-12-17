#!/usr/bin/env bash
# Deploys an image: ./deploy.sh <image>. Here a "server" is the machine the job runs on.
# The service's configuration comes from the environment of whoever deploys it.
set -euo pipefail

docker run --detach --quiet --name rates --publish 8000:8000 --env DATABASE_HOST "$1" > /dev/null
echo "deployed $1"
curl --silent --fail --retry 10 --retry-all-errors --retry-delay 1 http://localhost:8000/health
