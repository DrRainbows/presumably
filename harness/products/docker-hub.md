# Docker Hub

## Status

Recalled on 2026-11-26; known well. The `docker` command line is installed on this machine (version 28.3.2), and the probes below confirm that the inspection commands named here exist. The service itself was not queried, and every address is a lead.

## At a glance

- **Family:** 6, product data, configuration and change (built packages).
- **Memory for:** container images, public and private, each a stack of layers stored under the checksum of its content.
- **Engine:** none beyond storage by content.
- **Speak to it:** the standard registry interface that every container tool uses, and a second interface for the website's own data.
- **Unlike its family:** the default. An image name with no registry in it means Docker Hub. It is the clearest lesson anywhere in the difference between a name that moves and a name that cannot.

## Made because

Docker released its container tool in 2013 and the Hub with it, so that "run this" could fetch what it needed. A public shelf of ready images (a database, a web server, a language runtime) is what made containers spread.

## What it holds

- **Repository:** `<namespace>/<name>`. Official images have no namespace shown.
- **Tag:** a name such as `3.12` or `latest` that points at an image and can be moved to another at any time by the publisher.
- **Digest:** `sha256:` and a hash of the image's manifest. It names exactly one content and can never mean another.
- **Manifest:** the list of layers and a configuration, or for images built for several kinds of processor, a list of manifests.
- **Labels** inside the image configuration. By convention some name the source repository and the commit it was built from.

## The six things

Who published is an account, with marks for official images and verified publishers. Basis and "what it answers" exist only if the builder wrote the labels or attached a signed statement.

## Speak to it

- Tags of a repository: `GET https://hub.docker.com/v2/repositories/<namespace>/<name>/tags`.
- With container tools: `docker buildx imagetools inspect <image>:<tag>` prints the digest and the platforms without pulling. `skopeo inspect docker://<image>:<tag>` does the same.
- The registry interface itself needs a short-lived token first.

Things an agent gets wrong:

- Recording a tag as the version in use. Record the digest. `latest` today and `latest` next week are different images.
- Assuming a tag that looks like a version was never rebuilt. Many are rebuilt for security fixes under the same tag.
- Running into the limit on anonymous downloads and reading it as an outage.

## Hollow use

- Deployments that name `latest`.
- Private copies of public images, years old, never rebuilt.

## Without it

A store addressed by checksum is simple. What stays is knowing who published an image and whether to trust them.

## Probes

```probes
docker --version => Docker version
docker buildx imagetools inspect --help => --raw
docker manifest inspect --help => --verbose
```
