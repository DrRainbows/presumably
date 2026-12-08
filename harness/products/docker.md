# Docker

## Status

Checked in part on 2026-11-26 against the Docker client 28.3.2 and Compose v2.39.1 installed here. Lines marked (seen here) come from that. The engine was not running when checked, so nothing about images or containers on this machine was read. The rest was recalled the same day and is known well.

## At a glance

- **Family:** 8, making (the software factory).
- **Memory for:** a program packaged with everything it needs to run (an image), and the running copies of it (containers).
- **Engine:** it builds images in layers from a `Dockerfile`, and runs containers apart from each other on one machine.
- **Speak to it:** its command line. Reading commands answer in JSON on request.
- **Unlike its family:** it made the package and the way of running it the same everywhere, in 2013. The format is now an open standard, and other programs build and run the same images. See [Docker Hub](docker-hub.md) for where images are published.

## What it holds

- **Images,** each with layers and a history of how each layer was made.
- **Two kinds of name for an image.** A tag (`postgres:15`) can be moved to a different image. A digest (`sha256:…`) is a hash of the content and cannot.
- **Containers,** with a state, an exit code and logs.
- **Volumes,** where data that must outlive a container is kept.
- **A Compose file,** describing several containers that run together.

## Speak to it

- `docker ps -a`, `docker images --digests` (seen here in the help), `docker inspect <name>`, `docker history <image>`, `docker logs <container>`.
- `docker compose ps`, and `docker compose config`, which prints a Compose file with everything filled in.

Things an agent gets wrong:

- **Taking a tag for a fixed thing.** The compose file of this project's lab names its two images by tag (`postgres:15` and `eclipsesyson/syson:v2026.9.0`) (seen here). The same file can pull different content next year.
- **Taking a `Dockerfile` for a repeatable recipe.** A line that updates packages fetches whatever is current that day.
- **Forgetting that a container's own files vanish** when it is removed, unless they are on a volume.
- **Assuming the engine is running.** Here it was not: commands that need it failed with a connection error (seen here).
- **Removing things.** `rm`, `prune` and `down -v` destroy. Ask first.

## The six things

An image's history says how it was made, not by whom or why. Labels can carry the source commit, if the builder adds them.

## Patterns frozen in

G3 (a name that does not change), offered as the digest, with the movable tag as the everyday habit.

## Probes

```probes
docker --version => Docker version
docker --help => inspect
docker image ls --help => --digests
docker compose version => Docker Compose version
```
