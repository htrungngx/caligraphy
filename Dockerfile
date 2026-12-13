# syntax=docker/dockerfile:1.7
#
# Xin chữ site: build the static site, then serve it with unprivileged nginx.
#   docker build -t xin-chu .
#   docker run --rm -p 8080:8080 xin-chu        # http://localhost:8080
# Build args SITE_URL and BASE_PATH set canonical URLs and a sub-path (see site/README.md).

ARG NODE_VERSION=24

# ---- build -------------------------------------------------------------------
FROM node:${NODE_VERSION}-bookworm-slim AS build
ENV PNPM_HOME=/pnpm PATH=/pnpm:$PATH CI=true
RUN corepack enable
WORKDIR /app/site

# Dependencies first, for layer caching.
COPY site/package.json site/pnpm-lock.yaml site/pnpm-workspace.yaml ./
RUN --mount=type=cache,id=pnpm,target=/pnpm/store pnpm install --frozen-lockfile

# Inputs the data step reads from outside site/: the approved catalog and the Nôm font.
COPY output/batch-01/entries.json /app/output/batch-01/entries.json
COPY output/batch-01/crops /app/output/batch-01/crops
COPY output/batch-02/entries.json /app/output/batch-02/entries.json
COPY output/batch-02/crops /app/output/batch-02/crops
COPY reference/fonts/NomNaTong-Regular.ttf reference/fonts/LICENSE /app/reference/fonts/
COPY site/ ./

ARG SITE_URL=https://example.invalid
ARG BASE_PATH=/
ENV SITE_URL=${SITE_URL} BASE_PATH=${BASE_PATH}
RUN pnpm prepare-data && pnpm build

# ---- serve -------------------------------------------------------------------
FROM nginxinc/nginx-unprivileged:1.29-alpine AS serve
LABEL org.opencontainers.image.title="xin-chu" \
      org.opencontainers.image.description="Bilingual word page for a Vietnamese calligrapher (ông đồ)" \
      org.opencontainers.image.source="https://github.com/htrungngx/caligraphy"
COPY deploy/nginx.conf /etc/nginx/conf.d/default.conf
COPY deploy/security-headers.conf /etc/nginx/snippets/security-headers.conf
COPY --from=build /app/site/dist /usr/share/nginx/html
EXPOSE 8080
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
  CMD wget -q -O /dev/null http://127.0.0.1:8080/healthz || exit 1
