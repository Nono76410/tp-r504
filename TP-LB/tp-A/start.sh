#!/usr/bin/env bash

docker network create tplb

docker build -t im-nginx-lb .

mkdir -p shared1
mkdir -p shared2

docker run -d --rm \
  --name nginx1 \
  --network tplb \
  -p 81:80 \
  -v "./shared1:/usr/share/nginx/html" \
  nginx

docker run -d --rm \
  --name nginx2 \
  --network tplb \
  -p 82:80 \
  -v "./shared2:/usr/share/nginx/html" \
  nginx

docker run -d --rm \
  --name nginx-lb \
  --network tplb \
  -p 83:80 \
  im-nginx-lb

