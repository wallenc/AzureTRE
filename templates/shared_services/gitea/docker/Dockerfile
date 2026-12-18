ARG GITEA_TAG=1.15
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
        wget -nv -O /usr/local/share/ca-certificates/mysql.crt.pem "${CERTIFICATE_URL}" && update-ca-certificates; \
    fi
COPY configure_gitea_admin.sh /
# The script hides the secrets in the Gitea output, which goes to the console log.
ENTRYPOINT ["/bin/bash", "-c", "bash /configure_gitea_admin.sh & /usr/bin/entrypoint"]
