# Self-host the web build (e.g. on an India-region server). Build from the repository root:
#   docker build -f web/Dockerfile -t vision-bridge-eyecare-web .
#   docker run --rm -p 8080:80 vision-bridge-eyecare-web
FROM node:20-alpine AS build
WORKDIR /src
COPY index.html ./
COPY web ./web
RUN node web/build-web.mjs

FROM nginx:1.27-alpine
COPY web/nginx.conf /etc/nginx/conf.d/default.conf
COPY web/vb-headers.conf /etc/nginx/snippets/vb-headers.conf
COPY --from=build /src/dist /usr/share/nginx/html
RUN rm -f /usr/share/nginx/html/.htaccess /usr/share/nginx/html/_headers /usr/share/nginx/html/vercel.json
EXPOSE 80
