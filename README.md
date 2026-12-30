# Graphical Firefox in Docker on RHEL

This lab runs Firefox in a Docker container on RHEL 10. A browser-based remote display presents the container's graphical desktop without mounting the host's X11 or Wayland socket.

## Concept

Docker containers normally run processes without a physical display. A GUI application still needs a display server to draw its windows. This image supplies a virtual graphical desktop and a web interface that streams the desktop to your browser and sends keyboard and mouse input back.

The RHEL browser connects to port 5800 on the host. Docker forwards that connection to port 5800 in the container, where the remote-display interface presents Firefox. The Firefox window inside the page is the container application, not the host browser.

This differs from X11 or Wayland socket forwarding: the container does not need direct access to the host display server. The web interface is still sensitive, so this lab binds it to the loopback address.

## Prerequisites

Docker Engine running on RHEL, internet access, and a browser on the RHEL desktop. The example binds the web interface to localhost only.

## Step 1: Pull the image

```bash
docker pull jlesage/firefox
```

![Image pulled](screenshots/01-pull-firefox.png)

## Step 2: Start the GUI container

```bash
docker run -d --name lab-firefox -p 127.0.0.1:5800:5800 jlesage/firefox
```

![Container started](screenshots/02-start-gui.png)

## Step 3: Verify the container

```bash
docker ps
```

![Running container](screenshots/03-running-container.png)

## Step 4: Open the graphical interface

Open http://127.0.0.1:5800 in the RHEL browser. The Firefox window shown inside the page is running in the container.

![Firefox graphical interface](screenshots/04-firefox-web-gui.png)

## Security and alternatives

The example is for a local lab. Do not expose the unauthenticated HTTP interface to the internet. For remote access, configure authentication and TLS according to the image documentation, or use a secure tunnel. Another approach is forwarding a host display socket with appropriate authorization, but this grants the container access to the desktop display; avoid broad xhost permissions.

## Clean up

```bash
docker stop lab-firefox
docker rm lab-firefox
```

If the name or port is in use, inspect existing containers before changing them.

## Reference

[Firefox container documentation](https://github.com/jlesage/docker-firefox)

## PDF

See [the illustrated walkthrough](RHEL-Docker-GUI-Walkthrough.pdf).
