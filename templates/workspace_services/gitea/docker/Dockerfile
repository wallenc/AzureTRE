ARG GITEA_TAG=1.17.3
# Optional: set to a custom CA certificate URL (e.g. a corporate/TIC proxy root) to trust
# in addition to the base image's own CA bundle. Azure Database for MySQL's current CA
# roots are already included in an up-to-date Alpine ca-certificates package, so this is
# no longer required by default.
ARG CERTIFICATE_URL=

FROM gitea/gitea:${GITEA_TAG}
# need to pass args to stage
ARG CERTIFICATE_URL
# Refresh the Alpine CA trust store so it includes Azure's current MySQL CA roots, then
# optionally add a custom CA certificate if CERTIFICATE_URL is set.
RUN apk add --no-cache --upgrade ca-certificates \
    && if [ -n "${CERTIFICATE_URL}" ]; then \
        wget -q -O /usr/local/share/ca-certificates/mysql.crt.pem "${CERTIFICATE_URL}" && update-ca-certificates; \
    fi
COPY . /

RUN /usr/sbin/adduser -D -g users gitea

ENTRYPOINT ["/bin/bash", "-c",  "./configure_gitea.sh & /usr/bin/entrypoint"]
